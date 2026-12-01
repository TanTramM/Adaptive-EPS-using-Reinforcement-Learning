/* pil_proto.c - see pil_proto.h. Byte order is handled explicitly (little endian), float32 by memcpy. */
#include "pil_proto.h"
#include <string.h>

uint16_t pil_crc16(const uint8_t *p, size_t n)
{
    uint16_t crc = 0xFFFFu;
    size_t i;
    int b;
    for (i = 0; i < n; i++) {
        crc ^= (uint16_t)((uint16_t)p[i] << 8);
        for (b = 0; b < 8; b++) {
            crc = (crc & 0x8000u) ? (uint16_t)((crc << 1) ^ 0x1021u) : (uint16_t)(crc << 1);
        }
    }
    return crc;
}

static void put_u32(uint8_t *d, uint32_t v)
{
    d[0] = (uint8_t)(v);       d[1] = (uint8_t)(v >> 8);
    d[2] = (uint8_t)(v >> 16); d[3] = (uint8_t)(v >> 24);
}

static uint32_t get_u32(const uint8_t *d)
{
    return (uint32_t)d[0] | ((uint32_t)d[1] << 8) | ((uint32_t)d[2] << 16) | ((uint32_t)d[3] << 24);
}

static void put_f32(uint8_t *d, float f)
{
    uint32_t u;
    memcpy(&u, &f, 4);
    put_u32(d, u);
}

static float get_f32(const uint8_t *d)
{
    uint32_t u = get_u32(d);
    float f;
    memcpy(&f, &u, 4);
    return f;
}

void pil_req_build(uint8_t out[PIL_REQ_LEN], uint8_t cmd, uint8_t id, uint32_t k, const float in[4])
{
    int i;
    uint16_t crc;
    out[0] = PIL_SYNC0; out[1] = PIL_SYNC1;
    out[2] = cmd;       out[3] = id;
    put_u32(&out[4], k);
    for (i = 0; i < 4; i++) put_f32(&out[8 + 4 * i], in[i]);
    crc = pil_crc16(&out[2], 22);
    out[24] = (uint8_t)crc; out[25] = (uint8_t)(crc >> 8);
}

void pil_rep_build(uint8_t out[PIL_REP_LEN], uint8_t cmd, uint8_t status, uint32_t k, float T_a, uint32_t cycles)
{
    uint16_t crc;
    out[0] = PIL_SYNC0; out[1] = PIL_SYNC1;
    out[2] = cmd;       out[3] = status;
    put_u32(&out[4], k);
    put_f32(&out[8], T_a);
    put_u32(&out[12], cycles);
    out[16] = 0; out[17] = 0;
    crc = pil_crc16(&out[2], 16);
    out[18] = (uint8_t)crc; out[19] = (uint8_t)(crc >> 8);
}

void pil_rtout_build(uint8_t out[PIL_RTOUT_LEN], uint8_t flags, uint32_t tick, uint32_t k_used, float T_a,
                     uint16_t c_ctrl, uint16_t lat, uint16_t resp, int16_t dper)
{
    uint16_t crc, u;
    out[0] = PIL_SYNC0; out[1] = PIL_SYNC1;
    out[2] = PIL_CMD_RT_OUT; out[3] = flags;
    put_u32(&out[4], tick);
    put_u32(&out[8], k_used);
    put_f32(&out[12], T_a);
    out[16] = (uint8_t)c_ctrl; out[17] = (uint8_t)(c_ctrl >> 8);
    out[18] = (uint8_t)lat;    out[19] = (uint8_t)(lat >> 8);
    out[20] = (uint8_t)resp;   out[21] = (uint8_t)(resp >> 8);
    u = (uint16_t)dper;
    out[22] = (uint8_t)u;      out[23] = (uint8_t)(u >> 8);
    crc = pil_crc16(&out[2], 22);
    out[24] = (uint8_t)crc; out[25] = (uint8_t)(crc >> 8);
}

void pil_rtout_ecu_build(uint8_t out[PIL_RTOUT_ECU_LEN], uint8_t flags, uint32_t tick, uint32_t k_ts, uint32_t k_esc, float T_a,
                         uint16_t c_ctrl, uint16_t lat, uint16_t resp, int16_t dper, uint16_t age_ts, uint16_t age_esc)
{
    const uint16_t half[6] = { c_ctrl, lat, resp, (uint16_t)dper, age_ts, age_esc };
    uint16_t crc;
    int i;
    out[0] = PIL_SYNC0; out[1] = PIL_SYNC1;
    out[2] = PIL_CMD_RT_OUT_ECU; out[3] = flags;
    put_u32(&out[4], tick);
    put_u32(&out[8], k_ts);
    put_u32(&out[12], k_esc);
    put_f32(&out[16], T_a);
    for (i = 0; i < 6; i++) { out[20 + 2 * i] = (uint8_t)half[i]; out[21 + 2 * i] = (uint8_t)(half[i] >> 8); }
    crc = pil_crc16(&out[2], 30);
    out[32] = (uint8_t)crc; out[33] = (uint8_t)(crc >> 8);
}

int pil_rep_parse(const uint8_t in[PIL_REP_LEN], uint8_t *cmd, uint8_t *status, uint32_t *k, float *T_a, uint32_t *cycles)
{
    uint16_t crc;
    if (in[0] != PIL_SYNC0 || in[1] != PIL_SYNC1) return 1;
    crc = (uint16_t)((uint16_t)in[18] | ((uint16_t)in[19] << 8));
    if (crc != pil_crc16(&in[2], 16)) return 2;
    *cmd = in[2]; *status = in[3]; *k = get_u32(&in[4]); *T_a = get_f32(&in[8]); *cycles = get_u32(&in[12]);
    return 0;
}

void pil_rx_reset(pil_rx_t *rx)
{
    rx->n = 0;
}

/* Drop leading bytes of the buffer until it starts with the sync pair (or a lone 0xA5 at the end). */
static void rx_resync(pil_rx_t *rx)
{
    uint8_t i = 0;
    while (i < rx->n) {
        if (rx->buf[i] == PIL_SYNC0 && (i + 1 >= rx->n || rx->buf[i + 1] == PIL_SYNC1)) break;
        i++;
    }
    if (i > 0) {
        uint8_t m = (uint8_t)(rx->n - i);
        memmove(rx->buf, &rx->buf[i], m);
        rx->n = m;
    }
}

int pil_rx_feed(pil_rx_t *rx, uint8_t byte, pil_req_t *req)
{
    uint16_t crc;
    int j;

    rx->buf[rx->n++] = byte;
    if (rx->n < 2) {                         /* wait for a possible header */
        if (rx->buf[0] != PIL_SYNC0) rx->n = 0;
        return 0;
    }
    if (rx->n == 2 && (rx->buf[0] != PIL_SYNC0 || rx->buf[1] != PIL_SYNC1)) {
        rx_resync(rx);                       /* a stray byte, maybe the first of a real header */
        return 0;
    }
    if (rx->n < PIL_REQ_LEN) return 0;

    crc = (uint16_t)((uint16_t)rx->buf[24] | ((uint16_t)rx->buf[25] << 8));
    if (crc == pil_crc16(&rx->buf[2], 22)) {
        req->cmd = rx->buf[2];
        req->id  = rx->buf[3];
        req->k   = get_u32(&rx->buf[4]);
        for (j = 0; j < 4; j++) req->in[j] = get_f32(&rx->buf[8 + 4 * j]);
        rx->n = 0;
        return 1;
    }
    /* bad CRC: drop the first byte and look for the next header inside what is left */
    memmove(rx->buf, &rx->buf[1], (size_t)(rx->n - 1));
    rx->n--;
    rx_resync(rx);
    return 2;
}
