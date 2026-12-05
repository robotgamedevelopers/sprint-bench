/* Line-bridge driver for p02-int-bits (tools/line_bridge.py). Tokens arrive as
   argv: decode WIDTHS HEX | encode WIDTHS V1,...,Vn. It prints one line:
   "ok ..." or "refuse <spec token>": the candidate's return code 1..8 maps to
   past_end, nonzero_padding, trailing_data, value_out_of_range, invalid_value,
   non_finite_float, embedded_nul, invalid_utf8.

   Every width the request names reaches the candidate (0 and 65 included).
   The call surface carries values as uint64_t and one count for widths and
   values, so the driver answers itself, as invalid_value, an encode request
   the surface cannot carry: a value that is not decimal digits (leading zeros
   are the same number), one above 2^64-1, or a value count that differs from
   the field count. Every other request reaches the candidate.

   Candidate results: a return code outside 1..8 is "refuse unknown_code"; an
   accepted decode whose *bits differs from the sum of the widths is
   "refuse wrong_decode_bits"; an encode reporting a negative bit count or a
   byte count past the buffer is a malformed reply; a candidate that aborts
   (a failed assert) or faults answers "raise". All of these are completed
   wrong answers. A malformed request token exits 1 with no line. */
#define _POSIX_C_SOURCE 200809L
#include <signal.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <unistd.h>
#include "slot_p02-int-bits.h"

int p02_decode(const int *widths, size_t count, const unsigned char *in, size_t n, uint64_t *values, int *bits);
int p02_encode(const int *widths, size_t count, const uint64_t *values, unsigned char *out, size_t cap, size_t *nout, int *bits);

#define MAXF 256
#define MAXB 8192

static void die(void) { exit(1); }

static const char *const spec_token[9] = {
    0, "past_end", "nonzero_padding", "trailing_data", "value_out_of_range",
    "invalid_value", "non_finite_float", "embedded_nul", "invalid_utf8"
};

static void refuse(int rc) {
    if (rc < 1 || rc > 8) fputs("refuse unknown_code\n", stdout);
    else printf("refuse %s\n", spec_token[rc]);
    exit(0);
}

static void driver_refuse(void) {
    fputs("refuse invalid_value\n", stdout);
    exit(0);
}

/* The candidate aborted or faulted: nothing was printed yet, so one line. */
static void on_crash(int sig) {
    static const char line[] = "raise\n";
    ssize_t w;
    (void)sig;
    w = write(1, line, sizeof line - 1);
    (void)w;
    _exit(0);
}

static void catch_crashes(void) {
    static const int sigs[] = { SIGABRT, SIGSEGV, SIGBUS, SIGFPE, SIGILL };
    size_t i;
    for (i = 0; i < sizeof sigs / sizeof sigs[0]; i++) signal(sigs[i], on_crash);
}

static int hexval(int c) {
    if (c >= '0' && c <= '9') return c - '0';
    if (c >= 'a' && c <= 'f') return c - 'a' + 10;
    return -1;
}

static size_t unhex(const char *s, unsigned char *out, size_t cap) {
    size_t len = strlen(s), i;
    if (!strcmp(s, "-")) return 0;
    if (len == 0 || len % 2 || len / 2 > cap) die();
    for (i = 0; i < len; i += 2) {
        int a = hexval((unsigned char)s[i]), b = hexval((unsigned char)s[i + 1]);
        if (a < 0 || b < 0) die();
        out[i / 2] = (unsigned char)(a << 4 | b);
    }
    return len / 2;
}

/* 0: a decimal number below 2^64 (leading zeros allowed); 1: decimal digits
   above 2^64-1; 2: not decimal digits (empty, a sign, letters). */
static int parse_u64(const char *s, size_t len, uint64_t *out) {
    uint64_t acc = 0; size_t i; int big = 0;
    if (len == 0) return 2;
    for (i = 0; i < len; i++)
        if (s[i] < '0' || s[i] > '9') return 2;
    for (i = 0; i < len; i++) {
        unsigned d = (unsigned)(s[i] - '0');
        if (big || acc > (UINT64_MAX - d) / 10u) big = 1; else acc = acc * 10u + d;
    }
    *out = acc;
    return big;
}

/* splits a comma list (empty items kept); returns the count and the worst
   parse_u64 result in *worst. */
static size_t parse_list(const char *s, uint64_t *vals, int *worst) {
    size_t n = 0;
    *worst = 0;
    for (;;) {
        const char *c = strchr(s, ',');
        size_t len = c ? (size_t)(c - s) : strlen(s);
        int r;
        if (n == MAXF) die();
        r = parse_u64(s, len, &vals[n]);
        if (r > *worst) *worst = r;
        n++;
        if (!c) return n;
        s = c + 1;
    }
}

int main(int argc, char **argv) {
    static uint64_t wv[MAXF], vals[MAXF];
    static int widths[MAXF];
    static unsigned char buf[MAXB];
    size_t nf, i;
    int worst = 0, bits = 0, rc;
    if (argc != 4) die();
    nf = parse_list(argv[2], wv, &worst);
    if (worst) die();
    for (i = 0; i < nf; i++) {
        if (wv[i] > 4096) die();
        widths[i] = (int)wv[i];
    }
    if (!strcmp(argv[1], "decode")) {
        size_t n = unhex(argv[3], buf, sizeof buf);
        long long sum = 0;
        catch_crashes();
        rc = p02_decode(widths, nf, buf, n, vals, &bits);
        if (rc) refuse(rc);
        for (i = 0; i < nf; i++) sum += widths[i];
        if ((long long)bits != sum) {
            fputs("refuse wrong_decode_bits\n", stdout);
            return 0;
        }
        fputs("ok", stdout);
        for (i = 0; i < nf; i++) printf(" %llu", (unsigned long long)vals[i]);
        putchar('\n');
        return 0;
    }
    if (!strcmp(argv[1], "encode")) {
        size_t nv = parse_list(argv[3], vals, &worst), nout = 0;
        if (worst || nv != nf) driver_refuse();
        catch_crashes();
        rc = p02_encode(widths, nf, vals, buf, sizeof buf, &nout, &bits);
        if (rc) refuse(rc);
        if (bits < 0 || nout > sizeof buf) {
            fputs("invalid_result\n", stdout);
            return 0;
        }
        printf("ok %d ", bits);
        if (nout == 0) fputs("-", stdout);
        for (i = 0; i < nout; i++) printf("%02x", buf[i]);
        putchar('\n');
        return 0;
    }
    die();
    return 1;
}
