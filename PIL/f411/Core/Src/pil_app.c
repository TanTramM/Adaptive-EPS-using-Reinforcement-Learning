/* pil_app.c - PIL firmware application layer for STM32F411VET6 (see pil_app.h).
 *
 * Clock : with PIL_USE_HSE (and PIL_HSE_HZ = 8000000, HSE_VALUE) the 8 MHz crystal of the Discovery board -> PLL -> 100 MHz;
 *         if HSE does not start it falls back to HSI 16 MHz -> PLL -> 100 MHz (variable pil_clock_src, LED PD14).
 *         APB1 = 50 MHz (USART2), APB2 = 100 MHz.
 * UART  : USART2, PA2 = TX, PA3 = RX (AF7), 921600 baud 8N1, no flow control. Register-level driver
 *         (the HAL UART driver is not part of the project); receive by interrupt into a ring buffer.
 * Loop  : bytes -> pil_rx_feed -> INIT/STEP/PING -> reply. DWT->CYCCNT is read around exactly one ctrl_step call.
 *         RT_START switches to the real-time mode of pil_rt.c (ctrl_step from a 1 kHz timer) until RT_STOP.
 */
#include "main.h"
#include "pil_app.h"
#include "pil_proto.h"
#include "pil_rt.h"
#include "ctrl_api.h"
#include <string.h>

#define PIL_BAUD 921600u

#ifdef PIL_USE_HSE
#ifndef PIL_HSE_HZ
#error "define PIL_HSE_HZ (crystal frequency in Hz) together with PIL_USE_HSE"
#endif
#endif

#define RX_RING 256u                      /* power of two */
static volatile uint8_t  s_ring[RX_RING];
static volatile uint32_t s_head;          /* written by the ISR */
static volatile uint32_t s_tail;          /* read by the main loop */
static volatile uint32_t s_overrun;       /* ring full or USART overrun events (diagnostic) */

static pil_rx_t s_rx;
static uint8_t  s_inited;

/* 0 = HSI (fallback or HSE not selected), 1 = HSE crystal; readable over SWD (symbol pil_clock_src). */
volatile uint8_t pil_clock_src;

/* Try to bring up the 100 MHz PLL from the given source; returns HAL_OK on success. */
static HAL_StatusTypeDef pll_from(uint32_t use_hse)
{
    RCC_OscInitTypeDef osc = {0};
    RCC_ClkInitTypeDef clk = {0};

    if (use_hse) {
        osc.OscillatorType = RCC_OSCILLATORTYPE_HSE;
        osc.HSEState       = RCC_HSE_ON;              /* crystal, NOT bypass */
        osc.PLL.PLLM       = PIL_HSE_HZ / 1000000u;   /* 1 MHz PLL input */
        osc.PLL.PLLSource  = RCC_PLLSOURCE_HSE;
    } else {
        osc.OscillatorType = RCC_OSCILLATORTYPE_HSI;
        osc.HSIState       = RCC_HSI_ON;
        osc.HSICalibrationValue = RCC_HSICALIBRATION_DEFAULT;
        osc.PLL.PLLM       = 16;                      /* 16 MHz / 16 = 1 MHz */
        osc.PLL.PLLSource  = RCC_PLLSOURCE_HSI;
    }
    osc.PLL.PLLState = RCC_PLL_ON;
    osc.PLL.PLLN     = 200;                           /* VCO 200 MHz */
    osc.PLL.PLLP     = RCC_PLLP_DIV2;                 /* 100 MHz core */
    osc.PLL.PLLQ     = 4;
    if (HAL_RCC_OscConfig(&osc) != HAL_OK) return HAL_ERROR;

    clk.ClockType      = RCC_CLOCKTYPE_HCLK | RCC_CLOCKTYPE_SYSCLK | RCC_CLOCKTYPE_PCLK1 | RCC_CLOCKTYPE_PCLK2;
    clk.SYSCLKSource   = RCC_SYSCLKSOURCE_PLLCLK;
    clk.AHBCLKDivider  = RCC_SYSCLK_DIV1;
    clk.APB1CLKDivider = RCC_HCLK_DIV2;               /* 50 MHz (max 50) */
    clk.APB2CLKDivider = RCC_HCLK_DIV1;               /* 100 MHz */
    return HAL_RCC_ClockConfig(&clk, FLASH_LATENCY_3);
}

/* Status LEDs of the STM32F411E-Discovery: PD12 green = running on HSE, PD14 red = HSE failed, running on HSI. */
static void led_status(uint32_t hse_ok)
{
    GPIO_InitTypeDef g = {0};
    __HAL_RCC_GPIOD_CLK_ENABLE();
    g.Pin   = GPIO_PIN_12 | GPIO_PIN_14;
    g.Mode  = GPIO_MODE_OUTPUT_PP;
    g.Pull  = GPIO_NOPULL;
    g.Speed = GPIO_SPEED_FREQ_LOW;
    HAL_GPIO_Init(GPIOD, &g);
    HAL_GPIO_WritePin(GPIOD, hse_ok ? GPIO_PIN_12 : GPIO_PIN_14, GPIO_PIN_SET);
}

static void clock_config(void)
{
    __HAL_RCC_PWR_CLK_ENABLE();
    __HAL_PWR_VOLTAGESCALING_CONFIG(PWR_REGULATOR_VOLTAGE_SCALE1);

#ifdef PIL_USE_HSE
    if (pll_from(1u) == HAL_OK) {
        pil_clock_src = 1;
    } else {
        /* HSE did not start (timeout HSE_STARTUP_TIMEOUT = 100 ms): the system is still on HSI, so go back to the HSI PLL. */
        __HAL_RCC_HSE_CONFIG(RCC_HSE_OFF);
        if (pll_from(0u) != HAL_OK) Error_Handler();
        pil_clock_src = 0;
    }
    led_status(pil_clock_src);
#else
    if (pll_from(0u) != HAL_OK) Error_Handler();
    pil_clock_src = 0;
#endif
}

static void dwt_init(void)
{
    CoreDebug->DEMCR |= CoreDebug_DEMCR_TRCENA_Msk;
    DWT->CYCCNT = 0;
    DWT->CTRL |= DWT_CTRL_CYCCNTENA_Msk;
}

static void uart_init(void)
{
    GPIO_InitTypeDef g = {0};
    uint32_t pclk1;

    __HAL_RCC_GPIOA_CLK_ENABLE();
    __HAL_RCC_USART2_CLK_ENABLE();

    g.Pin       = GPIO_PIN_2 | GPIO_PIN_3;
    g.Mode      = GPIO_MODE_AF_PP;
    g.Pull      = GPIO_PULLUP;                    /* idle-high line also when the CP2102 is not connected */
    g.Speed     = GPIO_SPEED_FREQ_VERY_HIGH;
    g.Alternate = GPIO_AF7_USART2;
    HAL_GPIO_Init(GPIOA, &g);

    pclk1 = HAL_RCC_GetPCLK1Freq();
    USART2->CR1 = 0;
    USART2->CR2 = 0;
    USART2->CR3 = 0;
    USART2->BRR = (pclk1 + PIL_BAUD / 2u) / PIL_BAUD;   /* oversampling by 16: BRR = fck / baud, rounded */
    USART2->CR1 = USART_CR1_UE | USART_CR1_TE | USART_CR1_RE | USART_CR1_RXNEIE;

    HAL_NVIC_SetPriority(USART2_IRQn, 1, 0);
    HAL_NVIC_EnableIRQ(USART2_IRQn);
}

/* Strong definition overrides the weak vector in startup_stm32f411vetx.s. */
void USART2_IRQHandler(void)
{
    uint32_t sr = USART2->SR;
    if (sr & (USART_SR_RXNE | USART_SR_ORE)) {
        uint8_t d = (uint8_t)USART2->DR;          /* reading DR clears RXNE and ORE (after SR) */
        uint32_t next = (s_head + 1u) & (RX_RING - 1u);
        if (sr & USART_SR_ORE) s_overrun++;
        if (next != s_tail) {
            s_ring[s_head] = d;
            s_head = next;
        } else {
            s_overrun++;
        }
    }
}

static void uart_write(const uint8_t *p, uint32_t n)
{
    while (n--) {
        while (!(USART2->SR & USART_SR_TXE)) { }
        USART2->DR = *p++;
    }
    while (!(USART2->SR & USART_SR_TC)) { }
}

static void handle(const pil_req_t *r)
{
    uint8_t rep[PIL_REP_LEN];

    switch (r->cmd) {
    case PIL_CMD_PING:
        pil_rep_build(rep, r->cmd, PIL_ST_OK, r->k, 1.0f, SystemCoreClock);
        break;
    case PIL_CMD_INIT:
        if (r->id >= CTRL_MAP && r->id <= CTRL_MAPPID) {
            ctrl_init((ctrl_id_t)r->id);
            s_inited = 1;
            pil_rep_build(rep, r->cmd, PIL_ST_OK, r->k, 0.0f, 0u);
        } else {
            pil_rep_build(rep, r->cmd, PIL_ST_BAD_CMD, r->k, 0.0f, 0u);
        }
        break;
    case PIL_CMD_STEP:
        if (!s_inited) {
            pil_rep_build(rep, r->cmd, PIL_ST_NO_INIT, r->k, 0.0f, 0u);
        } else {
            ctrl_in_t in;
            uint32_t c0, c1;
            real_t ta;
            in.T_s = (real_t)r->in[0]; in.v = (real_t)r->in[1];
            in.a_y = (real_t)r->in[2]; in.T_a_lim = (real_t)r->in[3];
            c0 = DWT->CYCCNT;
            ta = ctrl_step(&in);
            c1 = DWT->CYCCNT;
            pil_rep_build(rep, r->cmd, PIL_ST_OK, r->k, (float)ta, c1 - c0);
        }
        break;
    case PIL_CMD_RT_START_ECU:
    case PIL_CMD_RT_START:
        if (r->id >= CTRL_MAP && r->id <= CTRL_MAPPID) {
            s_inited = 0;                             /* the step-by-step mode needs a new INIT afterwards */
            pil_rt_start(r->id, r->cmd == PIL_CMD_RT_START_ECU);   /* receiver on DMA before the PC sees the reply */
            pil_rep_build(rep, r->cmd, PIL_ST_OK, r->k, 0.0f, 0u);
        } else {
            pil_rep_build(rep, r->cmd, PIL_ST_BAD_CMD, r->k, 0.0f, 0u);
        }
        break;
    case PIL_CMD_RT_STOP:
        pil_rep_build(rep, r->cmd, PIL_ST_OK, pil_rt_stat(PIL_RT_STAT_TICKS), 0.0f, 0u);
        break;
    case PIL_CMD_RT_STAT:
        pil_rep_build(rep, r->cmd, PIL_ST_OK, r->id, 0.0f, pil_rt_stat(r->id));
        break;
    case PIL_CMD_RT_IN:
    case PIL_CMD_RT_TS:
    case PIL_CMD_RT_ESC:
        return;                                       /* outside the mode: ignored, no reply */
    default:
        pil_rep_build(rep, r->cmd, PIL_ST_BAD_CMD, r->k, 0.0f, 0u);
        break;
    }
    uart_write(rep, PIL_REP_LEN);
}

void pil_app_init(void)
{
    clock_config();
    SystemCoreClockUpdate();
    dwt_init();
    pil_rx_reset(&s_rx);
    s_inited = 0;
    uart_init();
}

void pil_app_poll(void)
{
    if (pil_rt_active()) {                    /* real-time mode: input comes through DMA (pil_rt.c) */
        pil_req_t req;
        if (pil_rt_poll(&req)) {              /* any other command ends the mode, then is handled as usual */
            pil_rt_stop();
            pil_rx_reset(&s_rx);
            s_tail = s_head;
            handle(&req);
        }
        return;
    }
    while (s_tail != s_head && !pil_rt_active()) {
        pil_req_t req;
        uint8_t d = s_ring[s_tail];
        int rc;
        s_tail = (s_tail + 1u) & (RX_RING - 1u);
        rc = pil_rx_feed(&s_rx, d, &req);
        if (rc == 1) {
            handle(&req);
        } else if (rc == 2) {
            uint8_t rep[PIL_REP_LEN];
            pil_rep_build(rep, 0u, PIL_ST_BAD_CRC, 0u, 0.0f, 0u);
            uart_write(rep, PIL_REP_LEN);
        }
    }
}
