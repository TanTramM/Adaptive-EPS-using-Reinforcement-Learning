/* ctrl_map.c - Map controller: T_a = H(z) [ sign(T_s) LUT(v, |T_s|) ]  (Model/original/Controllers/Map/Map.mdl).
 * Blocks: ZOH_T_s, ZOH_v (identity at the 1 ms sample), Lookup_M (2-D, linear, clip), Sign_T_s, Prod_T_a_map, Disc_H. */
#include "ctrl_impl.h"
#include "ctrl_params.h"

static ctrl_tf_t s_H;

void ctrl_map_init(void) { ctrl_tf_reset(&s_H); }

real_t ctrl_map_step(const ctrl_in_t *in)
{
    real_t aT = in->T_s < (real_t)0 ? -in->T_s : in->T_s;
    real_t Tmap = ctrl_sign(in->T_s) * ctrl_lut2_rows(MAP_V_BP, MAP_NV, MAP_ROW_START, MAP_KX, MAP_KY, in->v, aT);
    return ctrl_tf_step(&s_H, MAP_H_NUM, MAP_H_DEN, MAP_H_NB, Tmap);
}
