/* ctrl_impl.h - internal interfaces between ctrl.c and the three controller files (not part of the public API). */
#ifndef CTRL_IMPL_H
#define CTRL_IMPL_H

#include "ctrl_api.h"
#include "ctrl_common.h"

/* PID core (PID block of Model/original/Controllers/PID/PID.mdl; also the PID branch of MapPID).
 * u_P = Kp e; u_I integrates Ki e + Kaw (T_a_lim - T_a), forward Euler; u_D = c4 d(k-1) + c3 (T_s(k) - T_s(k-1)), e = T_s - T_d,ref. */
typedef struct {
    real_t Kp, Ki, Kaw, c3, c4, Ts;     /* c3 = Kd/(Tf+Ts), c4 = Tf/(Tf+Ts) */
    real_t uI, d, Ts_prev;              /* states: integrator, filtered derivative, previous T_s */
    real_t e_prev, Ta_prev;             /* error and T_a of the previous step, for its pending integrator update */
    int    pending;                     /* 0 before the first step */
} ctrl_pid_t;

void   ctrl_pid_reset(ctrl_pid_t *p, real_t Kp, real_t Ki, real_t Kaw, real_t c3, real_t c4, real_t Ts);
/* returns T_a = uExtra + u_P + u_I + u_D (uExtra = u_map of MapPID, 0 for PID); the anti-windup uses this full T_a.
 * T_a_lim_prev is the clipped T_a of the PREVIOUS step (ignored on the first call). */
real_t ctrl_pid_step(ctrl_pid_t *p, real_t T_s, real_t T_d_ref, real_t T_a_lim_prev, real_t uExtra);

/* Reference table T_d,ref(v, a_y) = sign(a_y) LUT(v, |a_y|) (subsystem Reference of PID and MapPID). */
real_t ctrl_ref(real_t v, real_t a_y);

void   ctrl_map_init(void);
real_t ctrl_map_step(const ctrl_in_t *in);
void   ctrl_pid_init(void);
real_t ctrl_pidctrl_step(const ctrl_in_t *in);
void   ctrl_mappid_init(void);
real_t ctrl_mappid_step(const ctrl_in_t *in);

#endif
