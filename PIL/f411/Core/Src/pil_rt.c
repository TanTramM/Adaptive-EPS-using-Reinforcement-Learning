/* pil_rt.c - see pil_rt.h.
 *
 * Timer  : TIM2 on APB1 (timer clock = 2 x 50 MHz = core clock), update interrupt every 1 ms, priority 0.
 * Input  : USART2_RX -> DMA1 stream 5 channel 4, circular buffer; the main loop parses it and publishes the newest RT_IN.
 * Output : one RT_OUT frame per tick, USART2_TX -> DMA1 stream 6 channel 4.
 * Pin    : PD13 high from the entry of the timer interrupt until the output frame is queued (for an external instrument).
 * Stop   : RT_STOP, or automatically after RT_IDLE_TICKS ticks without a new input.
 * ECU mode (RT_START_ECU): two sensor streams (RT_TS every 1 ms, RT_ESC every 10 ms) each kept in a double buffer; the timer
 *          starts when both have arrived; the tick runs ctrl_step_ecu (controller, assist limit, anti-windup) on the newest of
 *          each, and the output frame says which samples were used and how old they were.
 */
#include "main.h"
#include "pil_rt.h"
#include "ctrl_api.h"
#include <string.h>

#define RT_RX_LEN      1024u                  /* power of two */
#define RT_IDLE_TICKS  3000u                  /* 3 s without a new input */

static uint8_t   s_rx_dma[RT_RX_LEN];
static uint32_t  s_rx_pos;                    /* next byte to parse */
static pil_rx_t  s_parser;
static uint8_t   s_tx[PIL_RTOUT_ECU_LEN];

#define TS_STALE_US    2000u                  /* two periods of the T_s stream */
#define ESC_STALE_10US 2000u                  /* two periods of the ESC stream (20 ms) */

/* ECU mode: newest frame of each stream. The main loop writes the buffer that is not in use and then switches the index
 * (one byte store); the timer interrupt cannot be preempted by the main loop, so it always reads a complete frame. */
typedef struct { uint32_t k; uint32_t t_rx; float x[2]; } stream_t;
static stream_t         s_tsb[2], s_escb[2];
static volatile uint8_t s_tsi, s_esci;
static volatile uint32_t s_esc_count, s_ts_stale, s_esc_stale;
static uint8_t          s_ecu;

static void stream_publish(stream_t buf[2], volatile uint8_t *idx, const pil_req_t *req)
{
    uint8_t w = (uint8_t)(*idx ^ 1u);
    buf[w].t_rx = DWT->CYCCNT;
    buf[w].k    = req->k;
    buf[w].x[0] = req->in[0];
    buf[w].x[1] = req->in[1];
    __DMB();
    *idx = w;
}

static volatile uint8_t  s_active;            /* mode on */
static volatile uint8_t  s_running;           /* timer on */

/* newest input (written by the main loop with interrupts off, read by the timer interrupt) */
static volatile uint32_t s_in_k;
static volatile uint8_t  s_in_mode;
static volatile float    s_in[4];
static volatile uint32_t s_in_count;          /* RT_IN frames accepted */

/* state of the timer interrupt */
static uint32_t s_t_prev, s_k_prev, s_seen_count, s_idle;
static float    s_ta_prev;
static uint8_t  s_pending_flags;

/* counters */
static volatile uint32_t s_ticks, s_miss, s_maxctrl, s_maxdper, s_maxlat, s_maxresp, s_txdrop, s_rxbad, s_reuse;
static volatile uint64_t s_busy;

static uint16_t sat16(uint32_t v) { return (uint16_t)(v > 65535u ? 65535u : v); }

static void dma_stream_off(DMA_Stream_TypeDef *s)
{
    s->CR &= ~DMA_SxCR_EN;
    while (s->CR & DMA_SxCR_EN) { }
}

int pil_rt_active(void) { return s_active; }

void pil_rt_start(uint8_t id, uint8_t ecu)
{
    GPIO_InitTypeDef g = {0};

    pil_rt_stop();
    ctrl_init((ctrl_id_t)id);
    s_ecu = ecu;
    memset(s_tsb, 0, sizeof(s_tsb));
    memset(s_escb, 0, sizeof(s_escb));
    s_tsi = s_esci = 0u;
    s_esc_count = s_ts_stale = s_esc_stale = 0u;

    s_ticks = s_miss = s_maxctrl = s_maxdper = s_maxlat = s_maxresp = s_txdrop = s_rxbad = s_reuse = 0u;
    s_busy = 0u;
    s_in_k = 0u; s_in_mode = 0u; s_in_count = 0u;
    s_in[0] = s_in[1] = s_in[2] = s_in[3] = 0.0f;
    s_t_prev = 0u; s_k_prev = 0u; s_seen_count = 0u; s_idle = 0u;
    s_ta_prev = 0.0f; s_pending_flags = 0u;
    pil_rx_reset(&s_parser);

    __HAL_RCC_GPIOD_CLK_ENABLE();
    g.Pin = GPIO_PIN_13; g.Mode = GPIO_MODE_OUTPUT_PP; g.Pull = GPIO_NOPULL; g.Speed = GPIO_SPEED_FREQ_VERY_HIGH;
    HAL_GPIO_Init(GPIOD, &g);
    GPIOD->BSRR = (uint32_t)GPIO_PIN_13 << 16;

    /* serial port: from receive interrupt to DMA */
    __HAL_RCC_DMA1_CLK_ENABLE();
    USART2->CR1 &= ~USART_CR1_RXNEIE;
    (void)USART2->SR; (void)USART2->DR;       /* clear RXNE / ORE */
    dma_stream_off(DMA1_Stream5);
    dma_stream_off(DMA1_Stream6);
    DMA1->HIFCR = DMA_HIFCR_CTCIF5 | DMA_HIFCR_CHTIF5 | DMA_HIFCR_CTEIF5 | DMA_HIFCR_CDMEIF5 | DMA_HIFCR_CFEIF5 |
                  DMA_HIFCR_CTCIF6 | DMA_HIFCR_CHTIF6 | DMA_HIFCR_CTEIF6 | DMA_HIFCR_CDMEIF6 | DMA_HIFCR_CFEIF6;
    DMA1_Stream5->PAR  = (uint32_t)&USART2->DR;
    DMA1_Stream5->M0AR = (uint32_t)s_rx_dma;
    DMA1_Stream5->NDTR = RT_RX_LEN;
    DMA1_Stream5->FCR  = 0u;                  /* direct mode */
    DMA1_Stream5->CR   = (4u << DMA_SxCR_CHSEL_Pos) | DMA_SxCR_PL_1 | DMA_SxCR_MINC | DMA_SxCR_CIRC;
    DMA1_Stream5->CR  |= DMA_SxCR_EN;
    s_rx_pos = 0u;
    DMA1_Stream6->PAR  = (uint32_t)&USART2->DR;
    DMA1_Stream6->M0AR = (uint32_t)s_tx;
    DMA1_Stream6->FCR  = 0u;
    DMA1_Stream6->CR   = (4u << DMA_SxCR_CHSEL_Pos) | DMA_SxCR_PL_0 | DMA_SxCR_MINC | DMA_SxCR_DIR_0;
    USART2->CR3 |= USART_CR3_DMAR | USART_CR3_DMAT;

    /* timer: configured here, started by the first input */
    __HAL_RCC_TIM2_CLK_ENABLE();
    TIM2->CR1  = 0u;
    TIM2->PSC  = 0u;
    TIM2->ARR  = SystemCoreClock / 1000u - 1u;
    TIM2->EGR  = TIM_EGR_UG;                  /* load PSC and ARR */
    TIM2->SR   = 0u;
    TIM2->DIER = TIM_DIER_UIE;
    HAL_NVIC_SetPriority(TIM2_IRQn, 0, 0);
    HAL_NVIC_ClearPendingIRQ(TIM2_IRQn);
    HAL_NVIC_EnableIRQ(TIM2_IRQn);
    s_running = 0u;
    s_active  = 1u;
}

void pil_rt_stop(void)
{
    if (!s_active) return;
    TIM2->CR1 &= ~TIM_CR1_CEN;
    TIM2->DIER = 0u;
    HAL_NVIC_DisableIRQ(TIM2_IRQn);
    TIM2->SR = 0u;
    s_running = 0u;
    while (DMA1_Stream6->CR & DMA_SxCR_EN) { }        /* last frame leaves */
    while (!(USART2->SR & USART_SR_TC)) { }
    USART2->CR3 &= ~(USART_CR3_DMAR | USART_CR3_DMAT);
    dma_stream_off(DMA1_Stream5);
    (void)USART2->SR; (void)USART2->DR;
    USART2->CR1 |= USART_CR1_RXNEIE;                  /* back to the interrupt driver of pil_app.c */
    s_active = 0u;
}

int pil_rt_poll(pil_req_t *req)
{
    uint32_t wr = (RT_RX_LEN - DMA1_Stream5->NDTR) & (RT_RX_LEN - 1u);
    while (s_rx_pos != wr) {
        uint8_t d = s_rx_dma[s_rx_pos];
        int rc;
        s_rx_pos = (s_rx_pos + 1u) & (RT_RX_LEN - 1u);
        rc = pil_rx_feed(&s_parser, d, req);
        if (rc == 2) {
            s_rxbad++;                        /* no reply here: the transmitter belongs to the timer interrupt */
        } else if (rc == 1) {
            if (s_ecu && (req->cmd == PIL_CMD_RT_TS || req->cmd == PIL_CMD_RT_ESC)) {
                if (req->cmd == PIL_CMD_RT_TS) { stream_publish(s_tsb, &s_tsi, req); s_in_count++; }
                else                           { stream_publish(s_escb, &s_esci, req); s_esc_count++; }
                if (!s_running && s_in_count > 0u && s_esc_count > 0u && s_ticks == 0u) {
                    s_running = 1u;
                    TIM2->CNT = 0u;
                    TIM2->SR  = 0u;
                    TIM2->CR1 |= TIM_CR1_CEN;     /* first tick 1 ms after both streams are present */
                }
                continue;
            }
            if (s_ecu || req->cmd != PIL_CMD_RT_IN) return 1;
            __disable_irq();
            s_in_k    = req->k;
            s_in_mode = req->id;
            s_in[0] = req->in[0]; s_in[1] = req->in[1]; s_in[2] = req->in[2]; s_in[3] = req->in[3];
            s_in_count++;
            __enable_irq();
            if (!s_running && s_in_count == 1u) {
                s_running = 1u;
                TIM2->CNT = 0u;
                TIM2->SR  = 0u;
                TIM2->CR1 |= TIM_CR1_CEN;     /* first tick 1 ms after the first input */
            }
        }
    }
    return 0;
}

uint32_t pil_rt_stat(uint8_t item)
{
    switch (item) {
    case PIL_RT_STAT_TICKS:    return s_ticks;
    case PIL_RT_STAT_MISS:     return s_miss;
    case PIL_RT_STAT_MAXCTRL:  return s_maxctrl;
    case PIL_RT_STAT_MAXDPER:  return s_maxdper;
    case PIL_RT_STAT_MAXLAT:   return s_maxlat;
    case PIL_RT_STAT_MAXRESP:  return s_maxresp;
    case PIL_RT_STAT_TXDROP:   return s_txdrop;
    case PIL_RT_STAT_RXBAD:    return s_rxbad;
    case PIL_RT_STAT_REUSE:    return s_reuse;
    case PIL_RT_STAT_RXFRAMES: return s_in_count;
    case PIL_RT_STAT_BUSY:     return (uint32_t)(s_busy / 1000u);
    case PIL_RT_STAT_TSSTALE:  return s_ts_stale;
    case PIL_RT_STAT_ESCSTALE: return s_esc_stale;
    case PIL_RT_STAT_ESCFRAMES: return s_esc_count;
    default:                   return 0xFFFFFFFFu;
    }
}

/* Send the frame already built in s_tx, unless the previous one is still leaving. */
static void tx_start(uint32_t len)
{
    DMA1->HIFCR = DMA_HIFCR_CTCIF6 | DMA_HIFCR_CHTIF6 | DMA_HIFCR_CTEIF6 | DMA_HIFCR_CDMEIF6 | DMA_HIFCR_CFEIF6;
    DMA1_Stream6->NDTR = len;
    USART2->SR = ~USART_SR_TC;
    DMA1_Stream6->CR |= DMA_SxCR_EN;
}

static int tx_busy(void)
{
    if (DMA1_Stream6->CR & DMA_SxCR_EN) {     /* previous frame still being sent */
        s_txdrop++;
        s_pending_flags |= PIL_RTF_TXDROP;
        return 1;
    }
    return 0;
}

/* End of a tick: pin low, watchdog on the input stream, deadline check, load. */
static void tick_end(uint32_t t0, uint32_t lat)
{
    GPIOD->BSRR = (uint32_t)GPIO_PIN_13 << 16;

    /* watchdog: the PC stopped sending */
    if (s_in_count == s_seen_count) {
        if (++s_idle >= RT_IDLE_TICKS) { TIM2->CR1 &= ~TIM_CR1_CEN; s_running = 0u; }
    } else {
        s_seen_count = s_in_count; s_idle = 0u;
    }

    if (TIM2->SR & TIM_SR_UIF) { s_miss++; s_pending_flags |= PIL_RTF_MISS; }   /* next tick already due: deadline missed */
    s_busy += (uint64_t)(DWT->CYCCNT - t0) + lat;
}

static void tick_ecu(uint32_t t0, uint32_t lat)
{
    const stream_t a = s_tsb[s_tsi];          /* newest sample of each stream */
    const stream_t b = s_escb[s_esci];
    const uint32_t cpu = SystemCoreClock / 1000000u;   /* cycles per microsecond */
    uint32_t c0, c1, cyc, resp, age_ts, age_esc;
    int32_t  dper = 0;
    float    ta;
    uint8_t  flags;

    flags = s_pending_flags; s_pending_flags = 0u;
    if (s_ticks > 0u && a.k == s_k_prev) { flags |= PIL_RTF_REUSE; s_reuse++; }
    s_k_prev = a.k;

    c0 = DWT->CYCCNT;
    ta = (float)ctrl_step_ecu((real_t)a.x[0], (real_t)b.x[0], (real_t)b.x[1]);
    c1 = DWT->CYCCNT;
    s_ticks++;

    if (s_ticks > 1u) dper = (int32_t)(t0 - s_t_prev) - (int32_t)(SystemCoreClock / 1000u);
    s_t_prev = t0;
    cyc = c1 - c0;
    age_ts  = (t0 - a.t_rx) / cpu;            /* us */
    age_esc = (t0 - b.t_rx) / (10u * cpu);    /* 10 us */
    if (age_ts  > TS_STALE_US)    s_ts_stale++;
    if (age_esc > ESC_STALE_10US) s_esc_stale++;
    resp = TIM2->CNT;
    if (cyc  > s_maxctrl) s_maxctrl = cyc;
    if (lat  > s_maxlat)  s_maxlat  = lat;
    if (resp > s_maxresp) s_maxresp = resp;
    if ((uint32_t)(dper < 0 ? -dper : dper) > s_maxdper) s_maxdper = (uint32_t)(dper < 0 ? -dper : dper);

    if (!tx_busy()) {
        if (dper >  32767) dper =  32767;
        if (dper < -32768) dper = -32768;
        pil_rtout_ecu_build(s_tx, flags, s_ticks, a.k, b.k, ta, sat16(cyc), sat16(lat), sat16(resp), (int16_t)dper,
                            sat16(age_ts), sat16(age_esc));
        tx_start(PIL_RTOUT_ECU_LEN);
    }
}

/* Strong definition overrides the weak vector in startup_stm32f411vetx.s. */
void TIM2_IRQHandler(void)
{
    uint32_t lat = TIM2->CNT;                 /* cycles since the timer event */
    uint32_t t0  = DWT->CYCCNT;
    uint32_t c0, c1, k, resp, cyc;
    int32_t  dper = 0;
    ctrl_in_t in;
    float    x4, ta;
    uint8_t  flags;

    GPIOD->BSRR = GPIO_PIN_13;
    TIM2->SR = ~TIM_SR_UIF;

    if (s_ecu) {
        tick_ecu(t0, lat);
        tick_end(t0, lat);
        return;
    }

    k = s_in_k;
    in.T_s = (real_t)s_in[0]; in.v = (real_t)s_in[1]; in.a_y = (real_t)s_in[2];
    x4 = s_in[3];
    in.T_a_lim = (real_t)(s_in_mode ? s_ta_prev + x4 : x4);

    flags = s_pending_flags; s_pending_flags = 0u;
    if (s_ticks > 0u && k == s_k_prev) { flags |= PIL_RTF_REUSE; s_reuse++; }
    s_k_prev = k;

    c0 = DWT->CYCCNT;
    ta = (float)ctrl_step(&in);
    c1 = DWT->CYCCNT;
    s_ta_prev = ta;
    s_ticks++;

    if (s_ticks > 1u) dper = (int32_t)(t0 - s_t_prev) - (int32_t)(SystemCoreClock / 1000u);
    s_t_prev = t0;
    cyc = c1 - c0;
    resp = TIM2->CNT;
    if (cyc  > s_maxctrl) s_maxctrl = cyc;
    if (lat  > s_maxlat)  s_maxlat  = lat;
    if (resp > s_maxresp) s_maxresp = resp;
    if ((uint32_t)(dper < 0 ? -dper : dper) > s_maxdper) s_maxdper = (uint32_t)(dper < 0 ? -dper : dper);

    if (!tx_busy()) {
        if (dper >  32767) dper =  32767;
        if (dper < -32768) dper = -32768;
        pil_rtout_build(s_tx, flags, s_ticks, k, ta, sat16(cyc), sat16(lat), sat16(resp), (int16_t)dper);
        tx_start(PIL_RTOUT_LEN);
    }
    tick_end(t0, lat);
}
