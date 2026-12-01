/* ctrl.c - selects the controller (ctrl_api.h). */
#include "ctrl_impl.h"
#include "ctrl_params.h"

static ctrl_id_t s_id = (ctrl_id_t)0;
static real_t    s_lim_prev;            /* limited command of the previous step (ctrl_step_ecu) */

void ctrl_init(ctrl_id_t id)
{
    s_id = id;
    s_lim_prev = (real_t)0;
    switch (id) {
        case CTRL_MAP:    ctrl_map_init();    break;
        case CTRL_PID:    ctrl_pid_init();    break;
        case CTRL_MAPPID: ctrl_mappid_init(); break;
        default:          s_id = (ctrl_id_t)0; break;
    }
}

real_t ctrl_step(const ctrl_in_t *in)
{
    switch (s_id) {
        case CTRL_MAP:    return ctrl_map_step(in);
        case CTRL_PID:    return ctrl_pidctrl_step(in);
        case CTRL_MAPPID: return ctrl_mappid_step(in);
        default:          return (real_t)0;
    }
}

real_t ctrl_tamax(real_t v)
{
    return ctrl_lut1(TAMAX_V_BP, TAMAX_TABLE, TAMAX_N, v);
}

real_t ctrl_step_ecu(real_t T_s, real_t v, real_t a_y)
{
    ctrl_in_t in;
    real_t ta, m;
    in.T_s = T_s; in.v = v; in.a_y = a_y; in.T_a_lim = s_lim_prev;
    ta = ctrl_step(&in);
    m = ctrl_tamax(v);
    if (ta > m) ta = m;
    if (ta < -m) ta = -m;
    s_lim_prev = ta;
    return ta;
}
