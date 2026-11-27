/* ctrl.c - selects the controller (ctrl_api.h). */
#include "ctrl_impl.h"

static ctrl_id_t s_id = (ctrl_id_t)0;

void ctrl_init(ctrl_id_t id)
{
    s_id = id;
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
