/* pil_proto.h - serial packet format of the PIL link (PIL/docs/KeHoach_PIL.md section 3.3).
 * Hardware independent (C99, no HAL, no malloc): used by the STM32F411 firmware and testable on the PC.
 * Request  (PC -> chip), 26 bytes: A5 5A | cmd | id | k(u32 LE) | T_s v a_y T_a_lim (4 x float32 LE) | CRC16 (LE) over bytes 2..23.
 * Reply    (chip -> PC), 20 bytes: A5 5A | cmd | status | k(u32 LE) | T_a (float32 LE) | cycles(u32 LE) | 0 0 | CRC16 (LE) over bytes 2..17.
 * CRC-16/CCITT-FALSE: poly 0x1021, init 0xFFFF, no reflection, no final xor; check("123456789") = 0x29B1.
 */
#ifndef PIL_PROTO_H
#define PIL_PROTO_H

#include <stdint.h>
#include <stddef.h>

#define PIL_REQ_LEN 26
#define PIL_REP_LEN 20
#define PIL_SYNC0   0xA5u
#define PIL_SYNC1   0x5Au

#define PIL_CMD_INIT 0x01u
#define PIL_CMD_STEP 0x02u
#define PIL_CMD_PING 0x03u

/* Real-time mode (KeHoach_PIL.md section 11.0c): the chip runs ctrl_step from its own 1 kHz timer on the newest input it holds;
 * neither side waits for the other.
 *   RT_START  PC -> chip, id = controller 1..3: reset the controller and the counters, arm the mode (reply as usual).
 *             The timer starts with the first RT_IN.
 *   RT_IN     PC -> chip, normal 26-byte request, NO reply. k = PC step, in = T_s, v, a_y, x4. id = meaning of x4:
 *             0: x4 = T_a_lim (the limited command fed back by the actuator),
 *             1: x4 = saturation deficit T_a_lim - T_a of the command the PC applied; the chip uses T_a_lim = own previous T_a + x4.
 *   RT_OUT    chip -> PC, one 26-byte frame per timer tick (layout below).
 *   RT_STOP   PC -> chip: stop the timer, leave the mode (reply as usual; k = ticks done).
 *   RT_STAT   PC -> chip, id = item (PIL_RT_STAT_*), only outside the mode: reply field cycles = value. */
#define PIL_CMD_RT_START 0x04u
#define PIL_CMD_RT_IN    0x05u
#define PIL_CMD_RT_OUT   0x06u
#define PIL_CMD_RT_STOP  0x07u
#define PIL_CMD_RT_STAT  0x08u

/* ECU mode (KeHoach_PIL.md section 11.2): the chip runs ctrl_step_ecu (controller, assist limit, anti-windup) from its 1 kHz
 * timer; the PC plays the sensors and sends two streams at their own periods, never waiting for the chip.
 *   RT_START_ECU  PC -> chip, id = controller 1..3: as RT_START. The timer starts when both streams have been received once.
 *   RT_TS         PC -> chip, every 1 ms, NO reply: k = sequence number (PC step of the sample), in[0] = T_s.
 *   RT_ESC        PC -> chip, every 10 ms, NO reply: k = sequence number, in[0] = v, in[1] = a_y.
 *   RT_OUT_ECU    chip -> PC, one 34-byte frame per timer tick:
 *     A5 5A | 0C | flags | tick(u32) | k_ts(u32) | k_esc(u32) | T_a limited(f32) | c_ctrl(u16) | lat(u16) | resp(u16) | dper(i16) |
 *     age_ts(u16, us) | age_esc(u16, 10 us) | CRC16 over bytes 2..31.
 *     age_*: time from the reception of the used frame (end of its parsing) to the first instruction of the tick.
 *     c_ctrl: ctrl_step_ecu only; the other fields as in RT_OUT.
 *   RT_STOP and RT_STAT as above. */
#define PIL_CMD_RT_START_ECU 0x09u
#define PIL_CMD_RT_TS        0x0Au
#define PIL_CMD_RT_ESC       0x0Bu
#define PIL_CMD_RT_OUT_ECU   0x0Cu
#define PIL_RTOUT_ECU_LEN    34

#define PIL_RT_STAT_TSSTALE   11u   /* ticks whose newest T_s frame was older than 2 ms */
#define PIL_RT_STAT_ESCSTALE  12u   /* ticks whose newest ESC frame was older than 20 ms */
#define PIL_RT_STAT_ESCFRAMES 13u   /* RT_ESC frames accepted (RXFRAMES counts RT_TS in this mode) */

#define PIL_RTOUT_LEN 26
/* RT_OUT: A5 5A | 06 | flags | tick(u32) | k_used(u32) | T_a(f32) | c_ctrl(u16) | lat(u16) | resp(u16) | dper(i16) | CRC16 over bytes 2..23.
 * All times in core cycles (10 ns at 100 MHz). c_ctrl: ctrl_step only; lat: timer event to first instruction of the interrupt;
 * resp: timer event to output ready; dper: (start of this tick - start of the previous tick) - 1 ms. */
#define PIL_RTF_REUSE   0x01u   /* this tick used the same input (same k) as the previous tick */
#define PIL_RTF_MISS    0x02u   /* a deadline was missed since the previous frame */
#define PIL_RTF_TXDROP  0x04u   /* a frame was dropped since the previous frame (transmitter still busy) */

#define PIL_RT_STAT_TICKS    0u
#define PIL_RT_STAT_MISS     1u
#define PIL_RT_STAT_MAXCTRL  2u
#define PIL_RT_STAT_MAXDPER  3u
#define PIL_RT_STAT_MAXLAT   4u
#define PIL_RT_STAT_MAXRESP  5u
#define PIL_RT_STAT_TXDROP   6u
#define PIL_RT_STAT_RXBAD    7u
#define PIL_RT_STAT_REUSE    8u
#define PIL_RT_STAT_RXFRAMES 9u
#define PIL_RT_STAT_BUSY     10u  /* total cycles spent in the timer interrupt, divided by 1000 */

#define PIL_ST_OK      0u
#define PIL_ST_BAD_CRC 1u
#define PIL_ST_BAD_CMD 2u   /* unknown command, or INIT with a controller id outside 1..3 */
#define PIL_ST_NO_INIT 3u   /* STEP before INIT */

typedef struct {
    uint8_t  cmd;
    uint8_t  id;
    uint32_t k;
    float    in[4];         /* T_s, v, a_y, T_a_lim */
} pil_req_t;

typedef struct {
    uint8_t buf[PIL_REQ_LEN];
    uint8_t n;              /* bytes held in buf */
} pil_rx_t;

uint16_t pil_crc16(const uint8_t *p, size_t n);

/* Build a request frame (used by tests; the chip only parses requests). */
void pil_req_build(uint8_t out[PIL_REQ_LEN], uint8_t cmd, uint8_t id, uint32_t k, const float in[4]);

/* Build a reply frame. */
void pil_rep_build(uint8_t out[PIL_REP_LEN], uint8_t cmd, uint8_t status, uint32_t k, float T_a, uint32_t cycles);

/* Build an RT_OUT frame (layout above). */
void pil_rtout_build(uint8_t out[PIL_RTOUT_LEN], uint8_t flags, uint32_t tick, uint32_t k_used, float T_a,
                     uint16_t c_ctrl, uint16_t lat, uint16_t resp, int16_t dper);

/* Build an RT_OUT_ECU frame (layout above). */
void pil_rtout_ecu_build(uint8_t out[PIL_RTOUT_ECU_LEN], uint8_t flags, uint32_t tick, uint32_t k_ts, uint32_t k_esc, float T_a,
                         uint16_t c_ctrl, uint16_t lat, uint16_t resp, int16_t dper, uint16_t age_ts, uint16_t age_esc);

/* Parse a reply frame (used by tests). Returns 0 if header and CRC are good. */
int  pil_rep_parse(const uint8_t in[PIL_REP_LEN], uint8_t *cmd, uint8_t *status, uint32_t *k, float *T_a, uint32_t *cycles);

void pil_rx_reset(pil_rx_t *rx);

/* Feed one received byte. Returns:
 *   0 = need more bytes
 *   1 = a request with a good CRC is in *req
 *   2 = a full frame had a bad CRC (reply status PIL_ST_BAD_CRC; *req->k is not valid); the parser
 *       then drops the first byte and re-scans the rest for the next 0xA5 0x5A, so it resynchronises. */
int  pil_rx_feed(pil_rx_t *rx, uint8_t byte, pil_req_t *req);

#endif /* PIL_PROTO_H */
