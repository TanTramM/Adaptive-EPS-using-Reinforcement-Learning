/* pil_app.h - PIL application layer on STM32F411 (clock, USART2 register-level driver, packet loop).
 * Hand-written, kept outside the CubeMX-generated blocks so regenerating f411.ioc does not touch it.
 * Hooks: main.c USER CODE 2 calls pil_app_init(); USER CODE 3 (inside while(1)) calls pil_app_poll().
 */
#ifndef PIL_APP_H
#define PIL_APP_H

void pil_app_init(void);   /* 100 MHz clock, DWT cycle counter, USART2 921600 8N1 on PA2 (TX) and PA3 (RX) */
void pil_app_poll(void);   /* handles at most the bytes already received; call from the main loop */

#endif /* PIL_APP_H */
