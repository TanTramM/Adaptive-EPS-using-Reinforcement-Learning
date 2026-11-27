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
