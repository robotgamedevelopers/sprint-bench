// canary: sprint-corpus-12af12b8-41d9-4910-9fe8-2bfdcd0d54d7
// The gate driver: calls the functions with each case, each in its own process, and prints the
// raw result; tests/check.py judges. Do not edit.
#define _POSIX_C_SOURCE 200809L
#include <inttypes.h>
#include <math.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <sys/types.h>
#include <sys/wait.h>
#include <unistd.h>

#include "../432.h"

static int result_fd = -1;

static void fail(const char *why) {
    char buf[512];
    int n = snprintf(buf, sizeof buf, "{\"x\":\"%s\"}", why);
    if (write(result_fd, buf, (size_t)n) < 0) { _exit(3); }
    _exit(2);
}

static void emit_str(FILE *f, const char *s) {
    if (!s) { fputs("null", f); return; }
    fputc('"', f);
    for (const unsigned char *p = (const unsigned char *)s; *p; p++) {
        if (*p == '"' || *p == '\\') { fputc('\\', f); fputc(*p, f); }
        else if (*p < 0x20) { fprintf(f, "\\u%04x", *p); }
        else { fputc(*p, f); }
    }
    fputc('"', f);
}

static void emit0(FILE *f, double v) {
    if (!isfinite(v)) { fail("not a finite float"); }
    fprintf(f, "%.17g", v);
}

static void case0(FILE *cardgenStream) {
    double cardgenValue = median_trapezium(INT64_C(15), INT64_C(25), INT64_C(35));
    fputs("{\"v\":", cardgenStream);
    emit0(cardgenStream, cardgenValue);
    fputc('}', cardgenStream);
}
static void case1(FILE *cardgenStream) {
    double cardgenValue = median_trapezium(INT64_C(10), INT64_C(20), INT64_C(30));
    fputs("{\"v\":", cardgenStream);
    emit0(cardgenStream, cardgenValue);
    fputc('}', cardgenStream);
}
static void case2(FILE *cardgenStream) {
    double cardgenValue = median_trapezium(INT64_C(6), INT64_C(9), INT64_C(4));
    fputs("{\"v\":", cardgenStream);
    emit0(cardgenStream, cardgenValue);
    fputc('}', cardgenStream);
}
static void case3(FILE *cardgenStream) {
    double cardgenValue = median_trapezium(INT64_C(0), INT64_C(0), INT64_C(0));
    fputs("{\"v\":", cardgenStream);
    emit0(cardgenStream, cardgenValue);
    fputc('}', cardgenStream);
}
static void case4(FILE *cardgenStream) {
    double cardgenValue = median_trapezium(INT64_C(-88), INT64_C(0), INT64_C(0));
    fputs("{\"v\":", cardgenStream);
    emit0(cardgenStream, cardgenValue);
    fputc('}', cardgenStream);
}
static void case5(FILE *cardgenStream) {
    double cardgenValue = median_trapezium(INT64_C(-88), INT64_C(0), INT64_C(-88));
    fputs("{\"v\":", cardgenStream);
    emit0(cardgenStream, cardgenValue);
    fputc('}', cardgenStream);
}
static void case6(FILE *cardgenStream) {
    double cardgenValue = median_trapezium(INT64_C(1), INT64_C(0), INT64_C(1000000));
    fputs("{\"v\":", cardgenStream);
    emit0(cardgenStream, cardgenValue);
    fputc('}', cardgenStream);
}
static void case7(FILE *cardgenStream) {
    double cardgenValue = median_trapezium(INT64_C(0), INT64_C(999999), INT64_C(1000000));
    fputs("{\"v\":", cardgenStream);
    emit0(cardgenStream, cardgenValue);
    fputc('}', cardgenStream);
}
static void case8(FILE *cardgenStream) {
    double cardgenValue = median_trapezium(INT64_C(0), INT64_C(1000000), INT64_C(999998));
    fputs("{\"v\":", cardgenStream);
    emit0(cardgenStream, cardgenValue);
    fputc('}', cardgenStream);
}
static void case9(FILE *cardgenStream) {
    double cardgenValue = median_trapezium(INT64_C(1000001), INT64_C(0), INT64_C(1000000));
    fputs("{\"v\":", cardgenStream);
    emit0(cardgenStream, cardgenValue);
    fputc('}', cardgenStream);
}
static void case10(FILE *cardgenStream) {
    double cardgenValue = median_trapezium(INT64_C(1000000), INT64_C(0), INT64_C(1000000));
    fputs("{\"v\":", cardgenStream);
    emit0(cardgenStream, cardgenValue);
    fputc('}', cardgenStream);
}
static void case11(FILE *cardgenStream) {
    double cardgenValue = median_trapezium(INT64_C(1000001), INT64_C(1000000), INT64_C(0));
    fputs("{\"v\":", cardgenStream);
    emit0(cardgenStream, cardgenValue);
    fputc('}', cardgenStream);
}
static void case12(FILE *cardgenStream) {
    double cardgenValue = median_trapezium(INT64_C(0), INT64_C(10000001), INT64_C(1000000));
    fputs("{\"v\":", cardgenStream);
    emit0(cardgenStream, cardgenValue);
    fputc('}', cardgenStream);
}
static void case13(FILE *cardgenStream) {
    double cardgenValue = median_trapezium(INT64_C(-88), INT64_C(999999), INT64_C(10000001));
    fputs("{\"v\":", cardgenStream);
    emit0(cardgenStream, cardgenValue);
    fputc('}', cardgenStream);
}
static void case14(FILE *cardgenStream) {
    double cardgenValue = median_trapezium(INT64_C(10000000), INT64_C(1000001), INT64_C(1));
    fputs("{\"v\":", cardgenStream);
    emit0(cardgenStream, cardgenValue);
    fputc('}', cardgenStream);
}
static void case15(FILE *cardgenStream) {
    double cardgenValue = median_trapezium(INT64_C(-88), INT64_C(1000000), INT64_C(1000000));
    fputs("{\"v\":", cardgenStream);
    emit0(cardgenStream, cardgenValue);
    fputc('}', cardgenStream);
}
static void case16(FILE *cardgenStream) {
    double cardgenValue = median_trapezium(INT64_C(0), INT64_C(10000002), INT64_C(10000002));
    fputs("{\"v\":", cardgenStream);
    emit0(cardgenStream, cardgenValue);
    fputc('}', cardgenStream);
}
static void case17(FILE *cardgenStream) {
    double cardgenValue = median_trapezium(INT64_C(9999999), INT64_C(10000001), INT64_C(0));
    fputs("{\"v\":", cardgenStream);
    emit0(cardgenStream, cardgenValue);
    fputc('}', cardgenStream);
}
static void case18(FILE *cardgenStream) {
    double cardgenValue = median_trapezium(INT64_C(0), INT64_C(10000001), INT64_C(10000001));
    fputs("{\"v\":", cardgenStream);
    emit0(cardgenStream, cardgenValue);
    fputc('}', cardgenStream);
}
static void case19(FILE *cardgenStream) {
    double cardgenValue = median_trapezium(INT64_C(999997), INT64_C(999998), INT64_C(999997));
    fputs("{\"v\":", cardgenStream);
    emit0(cardgenStream, cardgenValue);
    fputc('}', cardgenStream);
}
static void case20(FILE *cardgenStream) {
    double cardgenValue = median_trapezium(INT64_C(1000001), INT64_C(999997), INT64_C(999998));
    fputs("{\"v\":", cardgenStream);
    emit0(cardgenStream, cardgenValue);
    fputc('}', cardgenStream);
}
static void case21(FILE *cardgenStream) {
    double cardgenValue = median_trapezium(INT64_C(-88), INT64_C(10000000), INT64_C(1000000));
    fputs("{\"v\":", cardgenStream);
    emit0(cardgenStream, cardgenValue);
    fputc('}', cardgenStream);
}
static void case22(FILE *cardgenStream) {
    double cardgenValue = median_trapezium(INT64_C(999999), INT64_C(1000000), INT64_C(1000000));
    fputs("{\"v\":", cardgenStream);
    emit0(cardgenStream, cardgenValue);
    fputc('}', cardgenStream);
}
static void case23(FILE *cardgenStream) {
    double cardgenValue = median_trapezium(INT64_C(1000000), INT64_C(999999), INT64_C(1000000));
    fputs("{\"v\":", cardgenStream);
    emit0(cardgenStream, cardgenValue);
    fputc('}', cardgenStream);
}
static void case24(FILE *cardgenStream) {
    double cardgenValue = median_trapezium(INT64_C(999997), INT64_C(1000001), INT64_C(1000001));
    fputs("{\"v\":", cardgenStream);
    emit0(cardgenStream, cardgenValue);
    fputc('}', cardgenStream);
}
static void case25(FILE *cardgenStream) {
    double cardgenValue = median_trapezium(INT64_C(999997), INT64_C(999998), INT64_C(10000000));
    fputs("{\"v\":", cardgenStream);
    emit0(cardgenStream, cardgenValue);
    fputc('}', cardgenStream);
}
static void case26(FILE *cardgenStream) {
    double cardgenValue = median_trapezium(INT64_C(999999), INT64_C(1000000), INT64_C(10000001));
    fputs("{\"v\":", cardgenStream);
    emit0(cardgenStream, cardgenValue);
    fputc('}', cardgenStream);
}

static const struct { const char *id; void (*run)(FILE *); } cases[] = {
    {"p000", case0},
    {"p001", case1},
    {"p002", case2},
    {"p003", case3},
    {"p004", case4},
    {"p005", case5},
    {"p006", case6},
    {"p007", case7},
    {"p008", case8},
    {"p009", case9},
    {"p010", case10},
    {"p011", case11},
    {"p012", case12},
    {"p013", case13},
    {"p014", case14},
    {"p015", case15},
    {"p016", case16},
    {"p017", case17},
    {"p018", case18},
    {"p019", case19},
    {"p020", case20},
    {"p021", case21},
    {"p022", case22},
    {"p023", case23},
    {"p024", case24},
    {"p025", case25},
    {"p026", case26},
};

int main(void) {
    for (size_t i = 0; i < sizeof cases / sizeof cases[0]; i++) {
        int fds[2];
        if (pipe(fds) != 0) { return 1; }
        fflush(stdout);
        pid_t pid = fork();
        if (pid < 0) { return 1; }
        if (pid == 0) {
            close(fds[0]);
            result_fd = fds[1];
            dup2(2, 1);
            char *buf = NULL;
            size_t len = 0;
            FILE *f = open_memstream(&buf, &len);
            if (!f) { _exit(3); }
            cases[i].run(f);
            fclose(f);
            size_t off = 0;
            while (off < len) {
                ssize_t w = write(result_fd, buf + off, len - off);
                if (w <= 0) { _exit(3); }
                off += (size_t)w;
            }
            _exit(0);
        }
        close(fds[1]);
        char *res = NULL;
        size_t n = 0, cap = 0;
        char chunk[4096];
        ssize_t got;
        while ((got = read(fds[0], chunk, sizeof chunk)) > 0) {
            if (n + (size_t)got + 1 > cap) { cap = (n + (size_t)got + 1) * 2; res = realloc(res, cap); if (!res) { return 1; } }
            memcpy(res + n, chunk, (size_t)got);
            n += (size_t)got;
        }
        close(fds[0]);
        int st = 0;
        waitpid(pid, &st, 0);
        if (n > 0 && WIFEXITED(st) && (WEXITSTATUS(st) == 0 || WEXITSTATUS(st) == 2)) {
            res[n] = 0;
            printf("@@case %s %s\n", cases[i].id, res);
        } else if (WIFSIGNALED(st)) {
            printf("@@case %s {\"x\":\"killed by signal %d\"}\n", cases[i].id, WTERMSIG(st));
        } else {
            printf("@@case %s {\"x\":\"exited with status %d and no result\"}\n", cases[i].id, WIFEXITED(st) ? WEXITSTATUS(st) : -1);
        }
        free(res);
    }
    return 0;
}
