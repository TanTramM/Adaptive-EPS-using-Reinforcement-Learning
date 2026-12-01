/* pil_rt_mex.c - PC side of the real-time PIL mode (Windows, Win32 serial port, no driver of our own).
 * Build: build_rt_mex.m. Protocol: PIL/c/pil_proto.h. Plan: PIL/docs/KeHoach_PIL.md section 11.0c.
 *
 *   pil_rt_mex('open', 'COM3')                    921600 8N1, overlapped I/O (writing never waits for the USB transfer)
 *   pil_rt_mex('close')
 *   r = pil_rt_mex('cmd', code, id)               one request, wait for its 20-byte reply: [status k T_a value]
 *   pil_rt_mex('begin', ctrlId, mode, high)       mode 3 (ECU, KeHoach_PIL.md 11.2): RT_START_ECU, the chip limits the command
 *                                                 itself; the PC sends T_s every step (RT_TS) and v, a_y every ESC_DIV steps
 *                                                 (RT_ESC). Older modes: RT_START; 0: send T_a_lim, 1: send the saturation
 *                                                 deficit T_a_lim - y(previous step). high = 1: process priority HIGH until 'end'
 *   y = pil_rt_mex('step', [T_s v a_y T_a_lim])   one control period: poll the port until (k-1) ms after the first call, send the
 *                                                 new input(s), return the newest output (mode 3 ignores T_a_lim)
 *   s = pil_rt_mex('end')                         RT_STOP, read the counters of the chip
 *   L = pil_rt_mex('log')                         per-step log of the PC and per-frame log of the chip output
 */
#include <windows.h>
#include <string.h>
#include <stdio.h>
#include "mex.h"
#include "pil_proto.h"

#define NMAX     200000          /* PC steps and chip frames kept per run (200 s) */
#define WSLOTS   32
#define ACC_LEN  65536
#define TS       0.001
#define MODE_ECU 3
#define ESC_DIV  10             /* ESC stream (v, a_y): one frame every 10 steps, the update period of sensors.json */

typedef struct { OVERLAPPED ov; uint8_t buf[PIL_REQ_LEN]; int pending; } wslot_t;

static HANDLE   h = INVALID_HANDLE_VALUE;
static HANDLE   rdEvent = NULL;
static wslot_t  ws[WSLOTS];
static int      wnext = 0;
static uint8_t  acc[ACC_LEN];
static int      nacc = 0;
static double   qpf = 1.0;
static LARGE_INTEGER t0;
static DWORD    oldPrio = 0;
static int      prioSet = 0, running = 0, mode = 0;
static float    yLatest = 0.0f, yPrev = 0.0f;
static uint32_t kUsed = 0, kEsc = 0, tickUsed = 0;
static long     nStep = 0, nRx = 0;
static long     badFrames = 0, writeWaits = 0, writeErrors = 0, otherReplies = 0, rxOver = 0;

/* PC log, one entry per step */
static double L_t[NMAX], L_wake[NMAX], L_y[NMAX], L_ku[NMAX], L_tick[NMAX], L_nrx[NMAX], L_u[NMAX][4], L_x4[NMAX], L_tin[NMAX];
static double L_kesc[NMAX], L_tsend[NMAX];
/* chip output log, one entry per frame */
static double R_kesc[NMAX], R_ageTs[NMAX], R_ageEsc[NMAX];
static double R_tick[NMAX], R_ku[NMAX], R_y[NMAX], R_c[NMAX], R_lat[NMAX], R_resp[NMAX], R_dper[NMAX], R_flags[NMAX], R_t[NMAX], R_pck[NMAX];

/* last 20-byte reply */
static int      repSeen = 0;
static uint8_t  repCmd = 0, repStatus = 0;
static uint32_t repK = 0, repCycles = 0;
static float    repTa = 0.0f;

static double now_s(void)
{
    LARGE_INTEGER t;
    QueryPerformanceCounter(&t);
    return (double)(t.QuadPart - t0.QuadPart) / qpf;
}

static void restore_prio(void)
{
    if (prioSet) { SetPriorityClass(GetCurrentProcess(), oldPrio); prioSet = 0; }
}

static void close_port(void)
{
    int i;
    restore_prio();
    running = 0;
    if (h != INVALID_HANDLE_VALUE) {
        CancelIo(h);
        CloseHandle(h);
        h = INVALID_HANDLE_VALUE;
    }
    for (i = 0; i < WSLOTS; i++) {
        if (ws[i].ov.hEvent) { CloseHandle(ws[i].ov.hEvent); ws[i].ov.hEvent = NULL; }
        ws[i].pending = 0;
    }
    if (rdEvent) { CloseHandle(rdEvent); rdEvent = NULL; }
}

static void at_exit(void) { close_port(); }

static void fail(const char *msg)
{
    char s[256];
    sprintf_s(s, sizeof(s), "%s (Windows error %lu)", msg, GetLastError());
    close_port();
    mexErrMsgIdAndTxt("pil_rt_mex:error", "%s", s);
}

static void open_port(const char *name)
{
    char path[64];
    DCB dcb;
    COMMTIMEOUTS to;
    LARGE_INTEGER f;
    int i;

    close_port();
    sprintf_s(path, sizeof(path), "\\\\.\\%s", name);
    h = CreateFileA(path, GENERIC_READ | GENERIC_WRITE, 0, NULL, OPEN_EXISTING, FILE_FLAG_OVERLAPPED, NULL);
    if (h == INVALID_HANDLE_VALUE) fail("cannot open the port");
    SetupComm(h, 65536, 65536);
    memset(&dcb, 0, sizeof(dcb));
    dcb.DCBlength = sizeof(dcb);
    if (!GetCommState(h, &dcb)) fail("GetCommState");
    dcb.BaudRate = 921600; dcb.ByteSize = 8; dcb.Parity = NOPARITY; dcb.StopBits = ONESTOPBIT;
    dcb.fBinary = TRUE; dcb.fParity = FALSE; dcb.fOutxCtsFlow = FALSE; dcb.fOutxDsrFlow = FALSE;
    dcb.fDtrControl = DTR_CONTROL_DISABLE; dcb.fRtsControl = RTS_CONTROL_DISABLE; dcb.fOutX = FALSE; dcb.fInX = FALSE;
    dcb.fNull = FALSE; dcb.fAbortOnError = FALSE; dcb.fDsrSensitivity = FALSE;
    if (!SetCommState(h, &dcb)) fail("SetCommState");
    memset(&to, 0, sizeof(to));
    to.ReadIntervalTimeout = MAXDWORD;          /* ReadFile returns at once with what has arrived */
    if (!SetCommTimeouts(h, &to)) fail("SetCommTimeouts");
    PurgeComm(h, PURGE_RXCLEAR | PURGE_TXCLEAR);
    rdEvent = CreateEventA(NULL, TRUE, FALSE, NULL);
    for (i = 0; i < WSLOTS; i++) { memset(&ws[i].ov, 0, sizeof(OVERLAPPED)); ws[i].ov.hEvent = CreateEventA(NULL, TRUE, TRUE, NULL); ws[i].pending = 0; }
    wnext = 0; nacc = 0;
    QueryPerformanceFrequency(&f); qpf = (double)f.QuadPart;
    QueryPerformanceCounter(&t0);
}

static void need_port(void)
{
    if (h == INVALID_HANDLE_VALUE) mexErrMsgIdAndTxt("pil_rt_mex:closed", "port is not open");
}

static void send_req(uint8_t cmd, uint8_t id, uint32_t k, const float in[4])
{
    wslot_t *s = &ws[wnext];
    DWORD n = 0;
    HANDLE ev;
    wnext = (wnext + 1) % WSLOTS;
    if (s->pending) {
        if (!HasOverlappedIoCompleted(&s->ov)) writeWaits++;
        if (!GetOverlappedResult(h, &s->ov, &n, TRUE)) writeErrors++;
        s->pending = 0;
    }
    ev = s->ov.hEvent;
    memset(&s->ov, 0, sizeof(OVERLAPPED));
    s->ov.hEvent = ev;
    ResetEvent(ev);
    pil_req_build(s->buf, cmd, id, k, in);
    if (!WriteFile(h, s->buf, PIL_REQ_LEN, NULL, &s->ov)) {
        if (GetLastError() != ERROR_IO_PENDING) fail("WriteFile");
    }
    s->pending = 1;
}

static uint32_t u32(const uint8_t *d) { return (uint32_t)d[0] | ((uint32_t)d[1] << 8) | ((uint32_t)d[2] << 16) | ((uint32_t)d[3] << 24); }
static uint16_t u16(const uint8_t *d) { return (uint16_t)((uint16_t)d[0] | ((uint16_t)d[1] << 8)); }
static float    f32(const uint8_t *d) { uint32_t u = u32(d); float f; memcpy(&f, &u, 4); return f; }

/* Take every complete frame out of the accumulator. */
static void parse(double t)
{
    int i = 0;
    while (nacc - i >= 3) {
        int len;
        uint8_t *p = acc + i;
        if (p[0] != PIL_SYNC0 || p[1] != PIL_SYNC1) { i++; continue; }
        len = (p[2] == PIL_CMD_RT_OUT) ? PIL_RTOUT_LEN : ((p[2] == PIL_CMD_RT_OUT_ECU) ? PIL_RTOUT_ECU_LEN : PIL_REP_LEN);
        if (nacc - i < len) break;
        if (u16(p + len - 2) != pil_crc16(p + 2, (size_t)(len - 4))) { badFrames++; i++; continue; }
        if (len == PIL_RTOUT_LEN) {
            yLatest = f32(p + 12); kUsed = u32(p + 8); tickUsed = u32(p + 4);
            if (nRx < NMAX) {
                R_flags[nRx] = p[3]; R_tick[nRx] = tickUsed; R_ku[nRx] = kUsed; R_y[nRx] = yLatest;
                R_c[nRx] = u16(p + 16); R_lat[nRx] = u16(p + 18); R_resp[nRx] = u16(p + 20); R_dper[nRx] = (int16_t)u16(p + 22);
                R_t[nRx] = t; R_pck[nRx] = (double)nStep; nRx++;
            }
        } else if (len == PIL_RTOUT_ECU_LEN) {
            yLatest = f32(p + 16); kUsed = u32(p + 8); kEsc = u32(p + 12); tickUsed = u32(p + 4);
            if (nRx < NMAX) {
                R_flags[nRx] = p[3]; R_tick[nRx] = tickUsed; R_ku[nRx] = kUsed; R_kesc[nRx] = kEsc; R_y[nRx] = yLatest;
                R_c[nRx] = u16(p + 20); R_lat[nRx] = u16(p + 22); R_resp[nRx] = u16(p + 24); R_dper[nRx] = (int16_t)u16(p + 26);
                R_ageTs[nRx] = u16(p + 28); R_ageEsc[nRx] = 10.0 * u16(p + 30);      /* both in microseconds */
                R_t[nRx] = t; R_pck[nRx] = (double)nStep; nRx++;
            }
        } else {
            uint8_t c, st; uint32_t k, cyc; float ta;
            if (pil_rep_parse(p, &c, &st, &k, &ta, &cyc) == 0) {
                repSeen = 1; repCmd = c; repStatus = st; repK = k; repTa = ta; repCycles = cyc; otherReplies++;
            }
        }
        i += len;
    }
    if (i > 0) { memmove(acc, acc + i, (size_t)(nacc - i)); nacc -= i; }
}

static int read_available(void)
{
    DWORD errs = 0, n = 0;
    COMSTAT st;
    OVERLAPPED ov;
    long before = nRx;
    if (!ClearCommError(h, &errs, &st)) fail("ClearCommError");
    if (errs & (CE_RXOVER | CE_OVERRUN)) rxOver++;
    if (st.cbInQue > 0) {
        DWORD want = st.cbInQue;
        if (want > (DWORD)(ACC_LEN - nacc)) want = (DWORD)(ACC_LEN - nacc);
        memset(&ov, 0, sizeof(ov));
        ov.hEvent = rdEvent;
        ResetEvent(rdEvent);
        if (!ReadFile(h, acc + nacc, want, NULL, &ov)) {
            if (GetLastError() != ERROR_IO_PENDING) fail("ReadFile");
        }
        if (!GetOverlappedResult(h, &ov, &n, TRUE)) fail("read result");
        nacc += (int)n;
        parse(now_s());
    }
    return (int)(nRx - before);
}

/* One request and its reply (frames of the real-time mode that arrive meanwhile are logged). */
static void transact(uint8_t cmd, uint8_t id)
{
    float z[4] = {0, 0, 0, 0};
    int attempt;
    for (attempt = 0; attempt < 3; attempt++) {
        double ts = now_s();
        repSeen = 0;
        send_req(cmd, id, 0u, z);
        while (now_s() - ts < 0.3) {
            read_available();
            if (repSeen && repCmd == cmd) return;
            Sleep(0);
        }
    }
    fail("no reply from the board");
}

static mxArray *column(const double *x, long n)
{
    mxArray *a = mxCreateDoubleMatrix((mwSize)n, 1, mxREAL);
    if (n > 0) memcpy(mxGetPr(a), x, (size_t)n * sizeof(double));
    return a;
}

void mexFunction(int nlhs, mxArray *plhs[], int nrhs, const mxArray *prhs[])
{
    char cmd[16];
    static int registered = 0;
    if (!registered) { mexAtExit(at_exit); registered = 1; }
    if (nrhs < 1 || mxGetString(prhs[0], cmd, sizeof(cmd)) != 0) mexErrMsgIdAndTxt("pil_rt_mex:args", "first argument: command string");

    if (strcmp(cmd, "step") == 0) {
        const double *u;
        float in[4];
        double t, target, tw, lim, tsend;
        long before;
        need_port();
        if (!running) mexErrMsgIdAndTxt("pil_rt_mex:notbegun", "call 'begin' first");
        if (nrhs < 2 || mxGetNumberOfElements(prhs[1]) != 4 || !mxIsDouble(prhs[1])) mexErrMsgIdAndTxt("pil_rt_mex:u", "step needs a 4-element double");
        u = mxGetPr(prhs[1]);
        tw = (nStep == 0) ? 0.0 : now_s();
        if (nStep == 0) QueryPerformanceCounter(&t0);
        nStep++;
        target = (double)(nStep - 1) * TS;
        before = nRx;
        while ((t = now_s()) < target) read_available();      /* frames are time stamped as they arrive while waiting */
        read_available();
        lim = u[3];
        tsend = now_s();
        if (mode == MODE_ECU) {
            float a[4] = {0, 0, 0, 0};
            a[0] = (float)u[0];
            in[3] = 0.0f;
            send_req(PIL_CMD_RT_TS, 0, (uint32_t)nStep, a);
            if ((nStep - 1) % ESC_DIV == 0) {
                a[0] = (float)u[1]; a[1] = (float)u[2];
                send_req(PIL_CMD_RT_ESC, 0, (uint32_t)nStep, a);
            }
        } else {
            in[0] = (float)u[0]; in[1] = (float)u[1]; in[2] = (float)u[2];
            in[3] = mode ? (float)((float)lim - yPrev) : (float)lim;
            yPrev = yLatest;
            send_req(PIL_CMD_RT_IN, (uint8_t)mode, (uint32_t)nStep, in);
        }
        if (nStep <= NMAX) {
            long i = nStep - 1;
            L_t[i] = t; L_wake[i] = tw; L_y[i] = yLatest; L_ku[i] = kUsed; L_tick[i] = tickUsed; L_nrx[i] = (double)(nRx - before);
            L_kesc[i] = kEsc; L_tsend[i] = tsend;
            L_u[i][0] = u[0]; L_u[i][1] = u[1]; L_u[i][2] = u[2]; L_u[i][3] = u[3]; L_x4[i] = in[3];
            L_tin[i] = now_s() - t;
        }
        plhs[0] = mxCreateDoubleScalar((double)yLatest);
        return;
    }

    if (strcmp(cmd, "open") == 0) {
        char name[32];
        if (nrhs < 2 || mxGetString(prhs[1], name, sizeof(name)) != 0) mexErrMsgIdAndTxt("pil_rt_mex:port", "port name missing");
        open_port(name);
        if (!mexIsLocked()) mexLock();
    } else if (strcmp(cmd, "close") == 0) {
        close_port();
        if (mexIsLocked()) mexUnlock();
    } else if (strcmp(cmd, "cmd") == 0) {
        double *o;
        need_port();
        if (nrhs < 3) mexErrMsgIdAndTxt("pil_rt_mex:args", "cmd needs code and id");
        transact((uint8_t)mxGetScalar(prhs[1]), (uint8_t)mxGetScalar(prhs[2]));
        plhs[0] = mxCreateDoubleMatrix(1, 4, mxREAL); o = mxGetPr(plhs[0]);
        o[0] = repStatus; o[1] = repK; o[2] = repTa; o[3] = repCycles;
    } else if (strcmp(cmd, "begin") == 0) {
        uint8_t id;
        need_port();
        if (nrhs < 4) mexErrMsgIdAndTxt("pil_rt_mex:args", "begin needs ctrlId, mode, high");
        id = (uint8_t)mxGetScalar(prhs[1]);
        mode = (int)mxGetScalar(prhs[2]);
        if (mode != 0 && mode != 1 && mode != MODE_ECU) mexErrMsgIdAndTxt("pil_rt_mex:args", "mode must be 0, 1 or 3");
        transact(PIL_CMD_RT_STOP, 0);                   /* in case a run was left open */
        PurgeComm(h, PURGE_RXCLEAR); nacc = 0;
        transact(mode == MODE_ECU ? PIL_CMD_RT_START_ECU : PIL_CMD_RT_START, id);
        if (repStatus != PIL_ST_OK) fail("RT_START refused");
        nStep = 0; nRx = 0; badFrames = 0; writeWaits = 0; writeErrors = 0; otherReplies = 0; rxOver = 0;
        yLatest = 0.0f; yPrev = 0.0f; kUsed = 0; kEsc = 0; tickUsed = 0;
        if (mxGetScalar(prhs[3]) != 0) {
            oldPrio = GetPriorityClass(GetCurrentProcess());
            if (SetPriorityClass(GetCurrentProcess(), HIGH_PRIORITY_CLASS)) prioSet = 1;
        }
        running = 1;
    } else if (strcmp(cmd, "end") == 0) {
        const char *names[] = {"ticks", "miss", "max_ctrl_cyc", "max_dper_cyc", "max_lat_cyc", "max_resp_cyc", "tx_drop", "rx_bad", "reuse",
                               "rx_frames", "busy_kcyc", "ts_stale", "esc_stale", "esc_frames", "pc_steps", "pc_frames", "pc_bad_frames",
                               "pc_write_waits", "pc_write_errors", "pc_rx_over"};
        double v[20];
        int i;
        double ts;
        need_port();
        if (!running) mexErrMsgIdAndTxt("pil_rt_mex:notbegun", "call 'begin' first");
        ts = now_s();
        while (now_s() - ts < 0.010) read_available();  /* frames still on the way */
        transact(PIL_CMD_RT_STOP, 0);
        restore_prio();
        running = 0;
        for (i = 0; i <= 13; i++) { transact(PIL_CMD_RT_STAT, (uint8_t)i); v[i] = repCycles; }
        v[14] = nStep; v[15] = nRx; v[16] = badFrames; v[17] = writeWaits; v[18] = writeErrors; v[19] = rxOver;
        plhs[0] = mxCreateStructMatrix(1, 1, 20, names);
        for (i = 0; i < 20; i++) mxSetFieldByNumber(plhs[0], 0, i, mxCreateDoubleScalar(v[i]));
    } else if (strcmp(cmd, "log") == 0) {
        const char *names[] = {"t", "t_enter", "y", "k_used", "tick_used", "n_rx", "u", "x4", "t_io", "rx_tick", "rx_k_used", "rx_y", "rx_ctrl_cyc",
                               "rx_lat_cyc", "rx_resp_cyc", "rx_dper_cyc", "rx_flags", "rx_t", "rx_pc_step", "k_esc", "t_send", "rx_k_esc",
                               "rx_age_ts_us", "rx_age_esc_us"};
        long n = nStep < NMAX ? nStep : NMAX, i, j;
        mxArray *U = mxCreateDoubleMatrix((mwSize)n, 4, mxREAL);
        double *pu = mxGetPr(U);
        for (i = 0; i < n; i++) for (j = 0; j < 4; j++) pu[i + j * n] = L_u[i][j];
        plhs[0] = mxCreateStructMatrix(1, 1, 24, names);
        mxSetFieldByNumber(plhs[0], 0, 0, column(L_t, n));
        mxSetFieldByNumber(plhs[0], 0, 1, column(L_wake, n));
        mxSetFieldByNumber(plhs[0], 0, 2, column(L_y, n));
        mxSetFieldByNumber(plhs[0], 0, 3, column(L_ku, n));
        mxSetFieldByNumber(plhs[0], 0, 4, column(L_tick, n));
        mxSetFieldByNumber(plhs[0], 0, 5, column(L_nrx, n));
        mxSetFieldByNumber(plhs[0], 0, 6, U);
        mxSetFieldByNumber(plhs[0], 0, 7, column(L_x4, n));
        mxSetFieldByNumber(plhs[0], 0, 8, column(L_tin, n));
        mxSetFieldByNumber(plhs[0], 0, 9, column(R_tick, nRx));
        mxSetFieldByNumber(plhs[0], 0, 10, column(R_ku, nRx));
        mxSetFieldByNumber(plhs[0], 0, 11, column(R_y, nRx));
        mxSetFieldByNumber(plhs[0], 0, 12, column(R_c, nRx));
        mxSetFieldByNumber(plhs[0], 0, 13, column(R_lat, nRx));
        mxSetFieldByNumber(plhs[0], 0, 14, column(R_resp, nRx));
        mxSetFieldByNumber(plhs[0], 0, 15, column(R_dper, nRx));
        mxSetFieldByNumber(plhs[0], 0, 16, column(R_flags, nRx));
        mxSetFieldByNumber(plhs[0], 0, 17, column(R_t, nRx));
        mxSetFieldByNumber(plhs[0], 0, 18, column(R_pck, nRx));
        mxSetFieldByNumber(plhs[0], 0, 19, column(L_kesc, n));
        mxSetFieldByNumber(plhs[0], 0, 20, column(L_tsend, n));
        mxSetFieldByNumber(plhs[0], 0, 21, column(R_kesc, nRx));
        mxSetFieldByNumber(plhs[0], 0, 22, column(R_ageTs, nRx));
        mxSetFieldByNumber(plhs[0], 0, 23, column(R_ageEsc, nRx));
    } else {
        mexErrMsgIdAndTxt("pil_rt_mex:cmd", "unknown command %s", cmd);
    }
}
