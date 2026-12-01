/* ctrl_api.h - public API of the hand-written C controllers (Map, PID, MapPID).
 * Shared by the MATLAB SIL MEX files and the STM32F411 firmware. C99, no HAL, no malloc.
 * Plan: PIL/docs/KeHoach_PIL.md section 3.2 (interface owned by the coordinating chat; do not change here).
 */
#ifndef CTRL_API_H
#define CTRL_API_H

#ifdef CTRL_USE_DOUBLE
typedef double real_t;
#else
typedef float real_t;
#endif

/* Same names and units as the Simulink input ports of the controller subsystems, with ONE exception in timing:
 * T_a_lim given to ctrl_step at step k is the clipped T_a of step k-1 (0 or anything at the first step, it is ignored),
 * because the clipped value of step k only exists after T_a(k) has been returned. T_s, v, a_y are those of step k. */
typedef struct { real_t T_s; real_t v; real_t a_y; real_t T_a_lim; } ctrl_in_t;

typedef enum { CTRL_MAP = 1, CTRL_PID = 2, CTRL_MAPPID = 3 } ctrl_id_t;

/* Select the controller and reset every state to the initial value of the Simulink model (all zero). */
void   ctrl_init(ctrl_id_t id);

/* One step, Ts_ctrl = 1 ms; returns T_a [N.m]. Ports a controller does not use are ignored
 * (Map uses T_s, v; PID and MapPID use T_s, v, a_y, T_a_lim). Returns 0 before the first ctrl_init. */
real_t ctrl_step(const ctrl_in_t *in);

/* ---- The step as the ECU runs it (KeHoach_PIL.md section 11.2): controller, assist limit and anti-windup in one place. ---- */

/* Assist limit T_a,max(v) [N.m], v [m/s]: table of ref.json, linear, clipped outside (block Lookup_Tamax of AssistLimit.mdl). */
real_t ctrl_tamax(real_t v);

/* One step of the ECU: ctrl_step with T_a_lim = the limited command of the previous step (kept here, 0 after ctrl_init),
 * then the clamp to +/- T_a_max(v) (Cal T_a_lim of Actuator.mdl). Returns the LIMITED command. */
real_t ctrl_step_ecu(real_t T_s, real_t v, real_t a_y);

#endif /* CTRL_API_H */
