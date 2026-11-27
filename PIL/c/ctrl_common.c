/* ctrl_common.c - see ctrl_common.h */
#include "ctrl_common.h"

real_t ctrl_sign(real_t x)
{
    if (x > (real_t)0) return (real_t)1;
    if (x < (real_t)0) return (real_t)-1;
    return (real_t)0;
}

/* index i with bp[i] <= x < bp[i+1], limited to [0, n-2]; x is already clipped to [bp[0], bp[n-1]] */
static unsigned int find_seg(const real_t *bp, unsigned int n, real_t x)
{
    unsigned int lo = 0, hi = n - 1;
    while (hi - lo > 1) {
        unsigned int mid = (lo + hi) >> 1;
        if (x >= bp[mid]) lo = mid; else hi = mid;
    }
    return lo;
}

static real_t clip(real_t x, real_t lo, real_t hi)
{
    if (x < lo) return lo;
    if (x > hi) return hi;
    return x;
}

real_t ctrl_lut1(const real_t *kx, const real_t *ky, unsigned int n, real_t x)
{
    unsigned int i;
    real_t f;
    if (n == 1) return ky[0];
    x = clip(x, kx[0], kx[n - 1]);
    i = find_seg(kx, n, x);
    f = (x - kx[i]) / (kx[i + 1] - kx[i]);
    return ky[i] + f * (ky[i + 1] - ky[i]);
}

real_t ctrl_lut2_grid(const real_t *bpx, unsigned int nx, const real_t *bpy, unsigned int ny,
                      const real_t *tab, real_t x, real_t y)
{
    unsigned int i, j;
    real_t fx, fy, a, b;
    x = clip(x, bpx[0], bpx[nx - 1]);
    y = clip(y, bpy[0], bpy[ny - 1]);
    i = find_seg(bpx, nx, x);
    j = find_seg(bpy, ny, y);
    fx = (x - bpx[i]) / (bpx[i + 1] - bpx[i]);
    fy = (y - bpy[j]) / (bpy[j + 1] - bpy[j]);
    a = tab[i * ny + j]       + fy * (tab[i * ny + j + 1]       - tab[i * ny + j]);
    b = tab[(i + 1) * ny + j] + fy * (tab[(i + 1) * ny + j + 1] - tab[(i + 1) * ny + j]);
    return a + fx * (b - a);
}

real_t ctrl_lut2_rows(const real_t *bpx, unsigned int nx, const unsigned int *rowStart,
                      const real_t *kx, const real_t *ky, real_t x, real_t y)
{
    unsigned int i;
    real_t fx, a, b;
    x = clip(x, bpx[0], bpx[nx - 1]);
    i = find_seg(bpx, nx, x);
    fx = (x - bpx[i]) / (bpx[i + 1] - bpx[i]);
    a = ctrl_lut1(kx + rowStart[i],     ky + rowStart[i],     rowStart[i + 1] - rowStart[i],         y);
    b = ctrl_lut1(kx + rowStart[i + 1], ky + rowStart[i + 1], rowStart[i + 2] - rowStart[i + 1],     y);
    return a + fx * (b - a);
}

void ctrl_tf_reset(ctrl_tf_t *s)
{
    unsigned int k;
    for (k = 0; k < CTRL_TF_MAXB; k++) s->w[k] = (real_t)0;
}

/* direct form II: w0 = u - a1 w1 - a2 w2 ...; y = b0 w0 + b1 w1 + b2 w2 ...; then shift the state */
real_t ctrl_tf_step(ctrl_tf_t *s, const real_t *num, const real_t *den, unsigned int nb, real_t u)
{
    real_t w0 = u, y;
    unsigned int k;
    for (k = 1; k < nb; k++) w0 -= den[k] * s->w[k - 1];
    y = num[0] * w0;
    for (k = 1; k < nb; k++) y += num[k] * s->w[k - 1];
    for (k = nb - 1; k > 0; k--) s->w[k] = s->w[k - 1];
    s->w[0] = w0;
    return y;
}
