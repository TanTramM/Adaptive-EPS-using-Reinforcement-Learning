/* ctrl_mappid.c - MapPID = Map branch (Cal T_a_map, Cal u_map) + PID branch in parallel
 * (Model/original/Controllers/MapPID/MapPID.mdl): T_a = u_map + u_P + u_I + u_D; anti-windup uses the full T_a. */
#include "ctrl_impl.h"
#include "ctrl_params.h"

static ctrl_tf_t  s_H;
static ctrl_pid_t s_pid;

void ctrl_mappid_init(void)
{
    ctrl_tf_reset(&s_H);
    ctrl_pid_reset(&s_pid, MAPPID_KP, MAPPID_KI, MAPPID_KAW, MAPPID_C3, MAPPID_C4, TS_CTRL);
}

real_t ctrl_mappid_step(const ctrl_in_t *in)
{
    real_t aT = in->T_s < (real_t)0 ? -in->T_s : in->T_s;
    real_t Tmap = ctrl_sign(in->T_s) * ctrl_lut2_rows(MAPPID_V_BP, MAPPID_NV, MAPPID_ROW_START, MAPPID_KX, MAPPID_KY, in->v, aT);
    real_t umap = ctrl_tf_step(&s_H, MAPPID_H_NUM, MAPPID_H_DEN, MAPPID_H_NB, Tmap);
    return ctrl_pid_step(&s_pid, in->T_s, ctrl_ref(in->v, in->a_y), in->T_a_lim, umap);
}
