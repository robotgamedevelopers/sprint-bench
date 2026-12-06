// canary: sprint-corpus-c009b78d-b8fc-4d6f-96ae-40859312f559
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

#include "../108.h"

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

static void emit0(FILE *f, int64_t v) {
    fprintf(f, "%" PRId64, v);
}

static void case0(FILE *f) {
    int64_t v = count_nums(((ex_list_int){NULL, 0}));
    fputs("{\"v\":", f);
    emit0(f, v);
    fputc('}', f);
}
static void case1(FILE *f) {
    int64_t v = count_nums(((ex_list_int){(int64_t[]){INT64_C(-1), INT64_C(-2), INT64_C(0)}, 3}));
    fputs("{\"v\":", f);
    emit0(f, v);
    fputc('}', f);
}
static void case2(FILE *f) {
    int64_t v = count_nums(((ex_list_int){(int64_t[]){INT64_C(1), INT64_C(1), INT64_C(2), INT64_C(-2), INT64_C(3), INT64_C(4), INT64_C(5)}, 7}));
    fputs("{\"v\":", f);
    emit0(f, v);
    fputc('}', f);
}
static void case3(FILE *f) {
    int64_t v = count_nums(((ex_list_int){(int64_t[]){INT64_C(1), INT64_C(6), INT64_C(9), INT64_C(-6), INT64_C(0), INT64_C(1), INT64_C(5)}, 7}));
    fputs("{\"v\":", f);
    emit0(f, v);
    fputc('}', f);
}
static void case4(FILE *f) {
    int64_t v = count_nums(((ex_list_int){(int64_t[]){INT64_C(1), INT64_C(100), INT64_C(98), INT64_C(-7), INT64_C(1), INT64_C(-1)}, 6}));
    fputs("{\"v\":", f);
    emit0(f, v);
    fputc('}', f);
}
static void case5(FILE *f) {
    int64_t v = count_nums(((ex_list_int){(int64_t[]){INT64_C(12), INT64_C(23), INT64_C(34), INT64_C(-45), INT64_C(-56), INT64_C(0)}, 6}));
    fputs("{\"v\":", f);
    emit0(f, v);
    fputc('}', f);
}
static void case6(FILE *f) {
    int64_t v = count_nums(((ex_list_int){(int64_t[]){INT64_C(0), INT64_C(1)}, 2}));
    fputs("{\"v\":", f);
    emit0(f, v);
    fputc('}', f);
}
static void case7(FILE *f) {
    int64_t v = count_nums(((ex_list_int){(int64_t[]){INT64_C(1)}, 1}));
    fputs("{\"v\":", f);
    emit0(f, v);
    fputc('}', f);
}
static void case8(FILE *f) {
    int64_t v = count_nums(((ex_list_int){(int64_t[]){INT64_C(0)}, 1}));
    fputs("{\"v\":", f);
    emit0(f, v);
    fputc('}', f);
}
static void case9(FILE *f) {
    int64_t v = count_nums(((ex_list_int){(int64_t[]){INT64_C(-7)}, 1}));
    fputs("{\"v\":", f);
    emit0(f, v);
    fputc('}', f);
}
static void case10(FILE *f) {
    int64_t v = count_nums(((ex_list_int){(int64_t[]){INT64_C(42)}, 1}));
    fputs("{\"v\":", f);
    emit0(f, v);
    fputc('}', f);
}
static void case11(FILE *f) {
    int64_t v = count_nums(((ex_list_int){(int64_t[]){INT64_C(0), INT64_C(0)}, 2}));
    fputs("{\"v\":", f);
    emit0(f, v);
    fputc('}', f);
}
static void case12(FILE *f) {
    int64_t v = count_nums(((ex_list_int){(int64_t[]){INT64_C(-30)}, 1}));
    fputs("{\"v\":", f);
    emit0(f, v);
    fputc('}', f);
}
static void case13(FILE *f) {
    int64_t v = count_nums(((ex_list_int){(int64_t[]){INT64_C(-2), INT64_C(0)}, 2}));
    fputs("{\"v\":", f);
    emit0(f, v);
    fputc('}', f);
}
static void case14(FILE *f) {
    int64_t v = count_nums(((ex_list_int){(int64_t[]){INT64_C(0), INT64_C(0), INT64_C(0)}, 3}));
    fputs("{\"v\":", f);
    emit0(f, v);
    fputc('}', f);
}
static void case15(FILE *f) {
    int64_t v = count_nums(((ex_list_int){(int64_t[]){INT64_C(0), INT64_C(666)}, 2}));
    fputs("{\"v\":", f);
    emit0(f, v);
    fputc('}', f);
}
static void case16(FILE *f) {
    int64_t v = count_nums(((ex_list_int){(int64_t[]){INT64_C(-1), INT64_C(0), INT64_C(1)}, 3}));
    fputs("{\"v\":", f);
    emit0(f, v);
    fputc('}', f);
}
static void case17(FILE *f) {
    int64_t v = count_nums(((ex_list_int){(int64_t[]){INT64_C(0), INT64_C(0), INT64_C(0), INT64_C(0)}, 4}));
    fputs("{\"v\":", f);
    emit0(f, v);
    fputc('}', f);
}
static void case18(FILE *f) {
    int64_t v = count_nums(((ex_list_int){(int64_t[]){INT64_C(0), INT64_C(1), INT64_C(-1), INT64_C(0)}, 4}));
    fputs("{\"v\":", f);
    emit0(f, v);
    fputc('}', f);
}
static void case19(FILE *f) {
    int64_t v = count_nums(((ex_list_int){(int64_t[]){INT64_C(-1), INT64_C(0), INT64_C(1), INT64_C(-1)}, 4}));
    fputs("{\"v\":", f);
    emit0(f, v);
    fputc('}', f);
}
static void case20(FILE *f) {
    int64_t v = count_nums(((ex_list_int){(int64_t[]){INT64_C(0), INT64_C(0), INT64_C(0), INT64_C(0), INT64_C(0)}, 5}));
    fputs("{\"v\":", f);
    emit0(f, v);
    fputc('}', f);
}
static void case21(FILE *f) {
    int64_t v = count_nums(((ex_list_int){(int64_t[]){INT64_C(0), INT64_C(-1), INT64_C(-20), INT64_C(30)}, 4}));
    fputs("{\"v\":", f);
    emit0(f, v);
    fputc('}', f);
}
static void case22(FILE *f) {
    int64_t v = count_nums(((ex_list_int){(int64_t[]){INT64_C(-1), INT64_C(0), INT64_C(1), INT64_C(-1), INT64_C(0)}, 5}));
    fputs("{\"v\":", f);
    emit0(f, v);
    fputc('}', f);
}
static void case23(FILE *f) {
    int64_t v = count_nums(((ex_list_int){(int64_t[]){INT64_C(99), INT64_C(-250), INT64_C(375)}, 3}));
    fputs("{\"v\":", f);
    emit0(f, v);
    fputc('}', f);
}
static void case24(FILE *f) {
    int64_t v = count_nums(((ex_list_int){(int64_t[]){INT64_C(0), INT64_C(0), INT64_C(0), INT64_C(0), INT64_C(0), INT64_C(0)}, 6}));
    fputs("{\"v\":", f);
    emit0(f, v);
    fputc('}', f);
}
static void case25(FILE *f) {
    int64_t v = count_nums(((ex_list_int){(int64_t[]){INT64_C(123), INT64_C(-456), INT64_C(789)}, 3}));
    fputs("{\"v\":", f);
    emit0(f, v);
    fputc('}', f);
}
static void case26(FILE *f) {
    int64_t v = count_nums(((ex_list_int){(int64_t[]){INT64_C(100), INT64_C(-250), INT64_C(375)}, 3}));
    fputs("{\"v\":", f);
    emit0(f, v);
    fputc('}', f);
}
static void case27(FILE *f) {
    int64_t v = count_nums(((ex_list_int){(int64_t[]){INT64_C(303), INT64_C(-404), INT64_C(-606)}, 3}));
    fputs("{\"v\":", f);
    emit0(f, v);
    fputc('}', f);
}
static void case28(FILE *f) {
    int64_t v = count_nums(((ex_list_int){(int64_t[]){INT64_C(999), INT64_C(666), INT64_C(-5555)}, 3}));
    fputs("{\"v\":", f);
    emit0(f, v);
    fputc('}', f);
}
static void case29(FILE *f) {
    int64_t v = count_nums(((ex_list_int){(int64_t[]){INT64_C(0), INT64_C(0), INT64_C(0), INT64_C(0), INT64_C(0), INT64_C(0), INT64_C(0)}, 7}));
    fputs("{\"v\":", f);
    emit0(f, v);
    fputc('}', f);
}
static void case30(FILE *f) {
    int64_t v = count_nums(((ex_list_int){(int64_t[]){INT64_C(-10), INT64_C(-20), INT64_C(-30), INT64_C(-40)}, 4}));
    fputs("{\"v\":", f);
    emit0(f, v);
    fputc('}', f);
}
static void case31(FILE *f) {
    int64_t v = count_nums(((ex_list_int){(int64_t[]){INT64_C(-1), INT64_C(303), INT64_C(1), INT64_C(-1), INT64_C(0), INT64_C(1)}, 6}));
    fputs("{\"v\":", f);
    emit0(f, v);
    fputc('}', f);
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
    {"p027", case27},
    {"p028", case28},
    {"p029", case29},
    {"p030", case30},
    {"p031", case31},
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
