/* pil_rt.h - real-time mode of the PIL firmware: ctrl_step called from the chip's own 1 kHz timer (TIM2), input = newest frame
 * received, one frame sent back per tick. Serial receive and transmit run on DMA1, so the timer interrupt is the only interrupt of
 * the control path. Plan: PIL/docs/KeHoach_PIL.md section 11.0c. Protocol: pil_proto.h.
 */
#ifndef PIL_RT_H
#define PIL_RT_H

#include <stdint.h>
#include "pil_proto.h"

/* Reset the controller and the counters and switch the serial port to DMA (call before replying to RT_START). */
void     pil_rt_start(uint8_t id, uint8_t ecu);   /* ecu 1: two sensor streams, ctrl_step_ecu */
/* Stop the timer, wait for the last frame, give the serial port back to the interrupt driver. Safe to call when not running. */
void     pil_rt_stop(void);
int      pil_rt_active(void);
/* Handle the bytes received by DMA; call from the main loop while the mode is active.
 * Returns 1 and fills *req when a request other than RT_IN arrived (the caller stops the mode and handles it). */
int      pil_rt_poll(pil_req_t *req);
uint32_t pil_rt_stat(uint8_t item);

#endif /* PIL_RT_H */
