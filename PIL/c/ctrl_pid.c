/* ctrl_pid.c - PID controller (Model/original/Controllers/PID/PID.mdl) and the PID core shared with MapPID.
 * Sums use the same signs as the Simulink blocks: Sum_eT = T_s - T_d_ref, Sum_aw = T_a_lim - T_a, Sum_dTs = T_s - UD_Ts,
 * Sum_d = Prod_b + Prod_a, Sum_dI = Prod_Ki + Prod_Kaw, Int_uI = forward Euler, IC 0; UD_Ts and UD_d have IC 0. */
#include "ctrl_impl.h"
#include "ctrl_params.h"

real_t ctrl_ref(real_t v, real_t a_y)
{
    real_t aa = a_y < (real_t)0 ? -a_y : a_y;
    return ctrl_sign(a_y) * ctrl_lut2_grid(REF_V_BP, REF_NV, REF_AY_BP, REF_NA, REF_TABLE, v, aa);
}

void ctrl_pid_reset(ctrl_pid_t *p, real_t Kp, real_t Ki, real_t Kaw, real_t c3, real_t c4, real_t Ts)
{
    p->Kp = Kp; p->Ki = Ki; p->Kaw = Kaw; p->c3 = c3; p->c4 = c4; p->Ts = Ts;
    p->uI = (real_t)0; p->d = (real_t)0; p->Ts_prev = (real_t)0;
    p->e_prev = (real_t)0; p->Ta_prev = (real_t)0; p->pending = 0;
}

real_t ctrl_pid_step(ctrl_pid_t *p, real_t T_s, real_t T_d_ref, real_t T_a_lim_prev, real_t uExtra)
{
    /* The clipped T_a of a step is only known after that step's T_a has left the controller, so the integrator update of
     * step k-1 is finished here, at the start of step k (same arithmetic as the Simulink forward Euler integrator, whose
     * output has no direct feedthrough from T_a_lim). Nothing is pending on the first call: T_a_lim_prev is ignored. */
    if (p->pending) {
        real_t dI = p->Ki * p->e_prev + p->Kaw * (T_a_lim_prev - p->Ta_prev);   /* back-calculation anti-windup */
        p->uI = p->uI + p->Ts * dI;
    }
    {
        real_t e   = T_s - T_d_ref;
        real_t uP  = p->Kp * e;
        real_t uD  = p->c3 * (T_s - p->Ts_prev) + p->c4 * p->d;
        real_t Ta  = uExtra + uP + p->uI + uD;
        p->d       = uD;
        p->Ts_prev = T_s;
        p->e_prev  = e;
        p->Ta_prev = Ta;
        p->pending = 1;
        return Ta;
    }
}

static ctrl_pid_t s_pid;

void ctrl_pid_init(void) { ctrl_pid_reset(&s_pid, PID_KP, PID_KI, PID_KAW, PID_C3, PID_C4, TS_CTRL); }

real_t ctrl_pidctrl_step(const ctrl_in_t *in)
{
    return ctrl_pid_step(&s_pid, in->T_s, ctrl_ref(in->v, in->a_y), in->T_a_lim, (real_t)0);
}
