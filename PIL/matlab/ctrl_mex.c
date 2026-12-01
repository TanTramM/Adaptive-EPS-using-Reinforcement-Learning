/* ctrl_mex.c - MATLAB gateway for the C controllers (SIL).
 *   ctrl_sil_d('init', id)              id 1 Map, 2 PID, 3 MapPID
 *   T_a = ctrl_sil_d('step', [T_s v a_y T_a_lim])
 *   T_a = ctrl_sil_d('run', U)          U is N x 4; one call, N steps in order (state continues from the last call)
 *   T_a = ctrl_sil_d('ecu', U)          U is N x 3 [T_s v a_y]: ctrl_step_ecu step by step, returns the LIMITED command
 *   m   = ctrl_sil_d('tamax', v)        assist limit T_a,max for every element of v [m/s]
 *   n   = ctrl_sil_d('realbytes')       sizeof(real_t): 8 for ctrl_sil_d, 4 for ctrl_sil_s
 * ctrl_sil_d is built with -DCTRL_USE_DOUBLE (real_t = double), ctrl_sil_s without it (real_t = float).
 * Inputs and outputs of MATLAB stay double; in the float build they are converted at the call. */
#include "mex.h"
#include <string.h>
#include "ctrl_api.h"

void mexFunction(int nlhs, mxArray *plhs[], int nrhs, const mxArray *prhs[])
{
    char cmd[16];
    if (nrhs < 1 || !mxIsChar(prhs[0])) mexErrMsgIdAndTxt("ctrl:usage", "first argument must be a command string");
    mxGetString(prhs[0], cmd, sizeof(cmd));

    if (strcmp(cmd, "init") == 0) {
        int id;
        if (nrhs < 2) mexErrMsgIdAndTxt("ctrl:usage", "init needs a controller id");
        id = (int)mxGetScalar(prhs[1]);
        if (id < 1 || id > 3) mexErrMsgIdAndTxt("ctrl:id", "controller id must be 1, 2 or 3");
        ctrl_init((ctrl_id_t)id);
    } else if (strcmp(cmd, "step") == 0) {
        const double *u; ctrl_in_t in;
        if (nrhs < 2 || mxGetNumberOfElements(prhs[1]) != 4) mexErrMsgIdAndTxt("ctrl:usage", "step needs [T_s v a_y T_a_lim]");
        u = mxGetPr(prhs[1]);
        in.T_s = (real_t)u[0]; in.v = (real_t)u[1]; in.a_y = (real_t)u[2]; in.T_a_lim = (real_t)u[3];
        plhs[0] = mxCreateDoubleScalar((double)ctrl_step(&in));
    } else if (strcmp(cmd, "run") == 0) {
        const double *u; double *y; mwSize n, k;
        if (nrhs < 2 || mxGetN(prhs[1]) != 4) mexErrMsgIdAndTxt("ctrl:usage", "run needs an N x 4 matrix");
        n = mxGetM(prhs[1]); u = mxGetPr(prhs[1]);
        plhs[0] = mxCreateDoubleMatrix(n, 1, mxREAL); y = mxGetPr(plhs[0]);
        for (k = 0; k < n; k++) {
            ctrl_in_t in;
            in.T_s = (real_t)u[k]; in.v = (real_t)u[k + n]; in.a_y = (real_t)u[k + 2 * n]; in.T_a_lim = (real_t)u[k + 3 * n];
            y[k] = (double)ctrl_step(&in);
        }
    } else if (strcmp(cmd, "ecu") == 0) {
        const double *u; double *y; mwSize n, k;
        if (nrhs < 2 || mxGetN(prhs[1]) != 3) mexErrMsgIdAndTxt("ctrl:usage", "ecu needs an N x 3 matrix [T_s v a_y]");
        n = mxGetM(prhs[1]); u = mxGetPr(prhs[1]);
        plhs[0] = mxCreateDoubleMatrix(n, 1, mxREAL); y = mxGetPr(plhs[0]);
        for (k = 0; k < n; k++) y[k] = (double)ctrl_step_ecu((real_t)u[k], (real_t)u[k + n], (real_t)u[k + 2 * n]);
    } else if (strcmp(cmd, "tamax") == 0) {
        const double *v; double *y; mwSize n, k;
        if (nrhs < 2) mexErrMsgIdAndTxt("ctrl:usage", "tamax needs v");
        n = mxGetNumberOfElements(prhs[1]); v = mxGetPr(prhs[1]);
        plhs[0] = mxCreateDoubleMatrix(n, 1, mxREAL); y = mxGetPr(plhs[0]);
        for (k = 0; k < n; k++) y[k] = (double)ctrl_tamax((real_t)v[k]);
    } else if (strcmp(cmd, "realbytes") == 0) {
        plhs[0] = mxCreateDoubleScalar((double)sizeof(real_t));
    } else {
        mexErrMsgIdAndTxt("ctrl:usage", "unknown command");
    }
    (void)nlhs;
}
