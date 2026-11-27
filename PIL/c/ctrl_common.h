/* ctrl_common.h - building blocks shared by the three controllers (lookup tables, discrete transfer function, sign). */
#ifndef CTRL_COMMON_H
#define CTRL_COMMON_H

#include "ctrl_api.h"

#define CTRL_TF_MAXB 4   /* max number of coefficients of a discrete transfer function (order <= 3) */

/* Simulink Signum: -1, 0, +1 (sign(0) = 0). */
real_t ctrl_sign(real_t x);

/* 1-D piecewise-linear interpolation on n knots (kx ascending), clipped outside the range
 * (Simulink n-D Lookup Table, "Linear point-slope", extrapolation "Clip"). */
real_t ctrl_lut1(const real_t *kx, const real_t *ky, unsigned int n, real_t x);

/* 2-D bilinear lookup on a full grid: tab is row-major, tab[i*ny + j] belongs to (bpx[i], bpy[j]); both inputs clipped. */
real_t ctrl_lut2_grid(const real_t *bpx, unsigned int nx, const real_t *bpy, unsigned int ny,
                      const real_t *tab, real_t x, real_t y);

/* 2-D lookup where every row i (breakpoint bpx[i]) is a piecewise-linear curve with its own knots
 * kx[rowStart[i] .. rowStart[i+1]-1], ky[...]. Equivalent to ctrl_lut2_grid on the dense grid when each
 * row is exactly piecewise linear between its knots (the exporter checks this). */
real_t ctrl_lut2_rows(const real_t *bpx, unsigned int nx, const unsigned int *rowStart,
                      const real_t *kx, const real_t *ky, real_t x, real_t y);

/* Discrete transfer function B(z)/A(z), direct form II like the Simulink Discrete Transfer Fcn block.
 * num and den hold nb coefficients each, descending powers of z, den[0] = 1. Initial state zero. */
typedef struct { real_t w[CTRL_TF_MAXB]; } ctrl_tf_t;
void   ctrl_tf_reset(ctrl_tf_t *s);
real_t ctrl_tf_step(ctrl_tf_t *s, const real_t *num, const real_t *den, unsigned int nb, real_t u);

#endif /* CTRL_COMMON_H */
