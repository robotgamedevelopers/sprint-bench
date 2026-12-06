// canary: sprint-corpus-df427ddc-a5fb-4dfa-952f-4a14c49945b3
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

#include "../custom_set.h"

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

static void emit0(FILE *f, bool v) {
    fputs(v ? "true" : "false", f);
}
static void emit2(FILE *f, int64_t v) {
    fprintf(f, "%" PRId64, v);
}
static void emit1(FILE *f, ex_list_int v) {
    if (v.len && !v.items) { fail("list with a length and no items"); }
    fputc('[', f);
    for (size_t i = 0; i < v.len; i++) { if (i) fputc(',', f); emit2(f, v.items[i]); }
    fputc(']', f);
}

static void case0(FILE *cardgenStream) {
    bool cardgenValue = is_empty(((ex_list_int){NULL, 0}));
    fputs("{\"v\":", cardgenStream);
    emit0(cardgenStream, cardgenValue);
    fputc('}', cardgenStream);
}
static void case1(FILE *cardgenStream) {
    bool cardgenValue = is_empty(((ex_list_int){(int64_t[]){INT64_C(1)}, 1}));
    fputs("{\"v\":", cardgenStream);
    emit0(cardgenStream, cardgenValue);
    fputc('}', cardgenStream);
}
static void case2(FILE *cardgenStream) {
    bool cardgenValue = contains(((ex_list_int){NULL, 0}), INT64_C(1));
    fputs("{\"v\":", cardgenStream);
    emit0(cardgenStream, cardgenValue);
    fputc('}', cardgenStream);
}
static void case3(FILE *cardgenStream) {
    bool cardgenValue = contains(((ex_list_int){(int64_t[]){INT64_C(1), INT64_C(2), INT64_C(3)}, 3}), INT64_C(1));
    fputs("{\"v\":", cardgenStream);
    emit0(cardgenStream, cardgenValue);
    fputc('}', cardgenStream);
}
static void case4(FILE *cardgenStream) {
    bool cardgenValue = contains(((ex_list_int){(int64_t[]){INT64_C(1), INT64_C(2), INT64_C(3)}, 3}), INT64_C(4));
    fputs("{\"v\":", cardgenStream);
    emit0(cardgenStream, cardgenValue);
    fputc('}', cardgenStream);
}
static void case5(FILE *cardgenStream) {
    bool cardgenValue = is_subset(((ex_list_int){NULL, 0}), ((ex_list_int){NULL, 0}));
    fputs("{\"v\":", cardgenStream);
    emit0(cardgenStream, cardgenValue);
    fputc('}', cardgenStream);
}
static void case6(FILE *cardgenStream) {
    bool cardgenValue = is_subset(((ex_list_int){NULL, 0}), ((ex_list_int){(int64_t[]){INT64_C(1)}, 1}));
    fputs("{\"v\":", cardgenStream);
    emit0(cardgenStream, cardgenValue);
    fputc('}', cardgenStream);
}
static void case7(FILE *cardgenStream) {
    bool cardgenValue = is_subset(((ex_list_int){(int64_t[]){INT64_C(1)}, 1}), ((ex_list_int){NULL, 0}));
    fputs("{\"v\":", cardgenStream);
    emit0(cardgenStream, cardgenValue);
    fputc('}', cardgenStream);
}
static void case8(FILE *cardgenStream) {
    bool cardgenValue = is_subset(((ex_list_int){(int64_t[]){INT64_C(1), INT64_C(2), INT64_C(3)}, 3}), ((ex_list_int){(int64_t[]){INT64_C(1), INT64_C(2), INT64_C(3)}, 3}));
    fputs("{\"v\":", cardgenStream);
    emit0(cardgenStream, cardgenValue);
    fputc('}', cardgenStream);
}
static void case9(FILE *cardgenStream) {
    bool cardgenValue = is_subset(((ex_list_int){(int64_t[]){INT64_C(1), INT64_C(2), INT64_C(3)}, 3}), ((ex_list_int){(int64_t[]){INT64_C(4), INT64_C(1), INT64_C(2), INT64_C(3)}, 4}));
    fputs("{\"v\":", cardgenStream);
    emit0(cardgenStream, cardgenValue);
    fputc('}', cardgenStream);
}
static void case10(FILE *cardgenStream) {
    bool cardgenValue = is_subset(((ex_list_int){(int64_t[]){INT64_C(1), INT64_C(2), INT64_C(3)}, 3}), ((ex_list_int){(int64_t[]){INT64_C(4), INT64_C(1), INT64_C(3)}, 3}));
    fputs("{\"v\":", cardgenStream);
    emit0(cardgenStream, cardgenValue);
    fputc('}', cardgenStream);
}
static void case11(FILE *cardgenStream) {
    bool cardgenValue = is_disjoint(((ex_list_int){NULL, 0}), ((ex_list_int){NULL, 0}));
    fputs("{\"v\":", cardgenStream);
    emit0(cardgenStream, cardgenValue);
    fputc('}', cardgenStream);
}
static void case12(FILE *cardgenStream) {
    bool cardgenValue = is_disjoint(((ex_list_int){NULL, 0}), ((ex_list_int){(int64_t[]){INT64_C(1)}, 1}));
    fputs("{\"v\":", cardgenStream);
    emit0(cardgenStream, cardgenValue);
    fputc('}', cardgenStream);
}
static void case13(FILE *cardgenStream) {
    bool cardgenValue = is_disjoint(((ex_list_int){(int64_t[]){INT64_C(1)}, 1}), ((ex_list_int){NULL, 0}));
    fputs("{\"v\":", cardgenStream);
    emit0(cardgenStream, cardgenValue);
    fputc('}', cardgenStream);
}
static void case14(FILE *cardgenStream) {
    bool cardgenValue = is_disjoint(((ex_list_int){(int64_t[]){INT64_C(1), INT64_C(2)}, 2}), ((ex_list_int){(int64_t[]){INT64_C(2), INT64_C(3)}, 2}));
    fputs("{\"v\":", cardgenStream);
    emit0(cardgenStream, cardgenValue);
    fputc('}', cardgenStream);
}
static void case15(FILE *cardgenStream) {
    bool cardgenValue = is_disjoint(((ex_list_int){(int64_t[]){INT64_C(1), INT64_C(2)}, 2}), ((ex_list_int){(int64_t[]){INT64_C(3), INT64_C(4)}, 2}));
    fputs("{\"v\":", cardgenStream);
    emit0(cardgenStream, cardgenValue);
    fputc('}', cardgenStream);
}
static void case16(FILE *cardgenStream) {
    bool cardgenValue = is_equal(((ex_list_int){NULL, 0}), ((ex_list_int){NULL, 0}));
    fputs("{\"v\":", cardgenStream);
    emit0(cardgenStream, cardgenValue);
    fputc('}', cardgenStream);
}
static void case17(FILE *cardgenStream) {
    bool cardgenValue = is_equal(((ex_list_int){NULL, 0}), ((ex_list_int){(int64_t[]){INT64_C(1), INT64_C(2), INT64_C(3)}, 3}));
    fputs("{\"v\":", cardgenStream);
    emit0(cardgenStream, cardgenValue);
    fputc('}', cardgenStream);
}
static void case18(FILE *cardgenStream) {
    bool cardgenValue = is_equal(((ex_list_int){(int64_t[]){INT64_C(1), INT64_C(2), INT64_C(3)}, 3}), ((ex_list_int){NULL, 0}));
    fputs("{\"v\":", cardgenStream);
    emit0(cardgenStream, cardgenValue);
    fputc('}', cardgenStream);
}
static void case19(FILE *cardgenStream) {
    bool cardgenValue = is_equal(((ex_list_int){(int64_t[]){INT64_C(1), INT64_C(2)}, 2}), ((ex_list_int){(int64_t[]){INT64_C(2), INT64_C(1)}, 2}));
    fputs("{\"v\":", cardgenStream);
    emit0(cardgenStream, cardgenValue);
    fputc('}', cardgenStream);
}
static void case20(FILE *cardgenStream) {
    bool cardgenValue = is_equal(((ex_list_int){(int64_t[]){INT64_C(1), INT64_C(2), INT64_C(3)}, 3}), ((ex_list_int){(int64_t[]){INT64_C(1), INT64_C(2), INT64_C(4)}, 3}));
    fputs("{\"v\":", cardgenStream);
    emit0(cardgenStream, cardgenValue);
    fputc('}', cardgenStream);
}
static void case21(FILE *cardgenStream) {
    bool cardgenValue = is_equal(((ex_list_int){(int64_t[]){INT64_C(1), INT64_C(2), INT64_C(3)}, 3}), ((ex_list_int){(int64_t[]){INT64_C(1), INT64_C(2), INT64_C(3), INT64_C(4)}, 4}));
    fputs("{\"v\":", cardgenStream);
    emit0(cardgenStream, cardgenValue);
    fputc('}', cardgenStream);
}
static void case22(FILE *cardgenStream) {
    bool cardgenValue = is_equal(((ex_list_int){(int64_t[]){INT64_C(1)}, 1}), ((ex_list_int){(int64_t[]){INT64_C(1), INT64_C(1)}, 2}));
    fputs("{\"v\":", cardgenStream);
    emit0(cardgenStream, cardgenValue);
    fputc('}', cardgenStream);
}
static void case23(FILE *cardgenStream) {
    ex_list_int cardgenValue = add_element(((ex_list_int){NULL, 0}), INT64_C(3));
    fputs("{\"v\":", cardgenStream);
    emit1(cardgenStream, cardgenValue);
    fputc('}', cardgenStream);
}
static void case24(FILE *cardgenStream) {
    ex_list_int cardgenValue = add_element(((ex_list_int){(int64_t[]){INT64_C(1), INT64_C(2), INT64_C(4)}, 3}), INT64_C(3));
    fputs("{\"v\":", cardgenStream);
    emit1(cardgenStream, cardgenValue);
    fputc('}', cardgenStream);
}
static void case25(FILE *cardgenStream) {
    ex_list_int cardgenValue = add_element(((ex_list_int){(int64_t[]){INT64_C(1), INT64_C(2), INT64_C(3)}, 3}), INT64_C(3));
    fputs("{\"v\":", cardgenStream);
    emit1(cardgenStream, cardgenValue);
    fputc('}', cardgenStream);
}
static void case26(FILE *cardgenStream) {
    ex_list_int cardgenValue = intersection(((ex_list_int){NULL, 0}), ((ex_list_int){NULL, 0}));
    fputs("{\"v\":", cardgenStream);
    emit1(cardgenStream, cardgenValue);
    fputc('}', cardgenStream);
}
static void case27(FILE *cardgenStream) {
    ex_list_int cardgenValue = intersection(((ex_list_int){NULL, 0}), ((ex_list_int){(int64_t[]){INT64_C(3), INT64_C(2), INT64_C(5)}, 3}));
    fputs("{\"v\":", cardgenStream);
    emit1(cardgenStream, cardgenValue);
    fputc('}', cardgenStream);
}
static void case28(FILE *cardgenStream) {
    ex_list_int cardgenValue = intersection(((ex_list_int){(int64_t[]){INT64_C(1), INT64_C(2), INT64_C(3), INT64_C(4)}, 4}), ((ex_list_int){NULL, 0}));
    fputs("{\"v\":", cardgenStream);
    emit1(cardgenStream, cardgenValue);
    fputc('}', cardgenStream);
}
static void case29(FILE *cardgenStream) {
    ex_list_int cardgenValue = intersection(((ex_list_int){(int64_t[]){INT64_C(1), INT64_C(2), INT64_C(3)}, 3}), ((ex_list_int){(int64_t[]){INT64_C(4), INT64_C(5), INT64_C(6)}, 3}));
    fputs("{\"v\":", cardgenStream);
    emit1(cardgenStream, cardgenValue);
    fputc('}', cardgenStream);
}
static void case30(FILE *cardgenStream) {
    ex_list_int cardgenValue = intersection(((ex_list_int){(int64_t[]){INT64_C(1), INT64_C(2), INT64_C(3), INT64_C(4)}, 4}), ((ex_list_int){(int64_t[]){INT64_C(3), INT64_C(2), INT64_C(5)}, 3}));
    fputs("{\"v\":", cardgenStream);
    emit1(cardgenStream, cardgenValue);
    fputc('}', cardgenStream);
}
static void case31(FILE *cardgenStream) {
    ex_list_int cardgenValue = difference(((ex_list_int){NULL, 0}), ((ex_list_int){NULL, 0}));
    fputs("{\"v\":", cardgenStream);
    emit1(cardgenStream, cardgenValue);
    fputc('}', cardgenStream);
}
static void case32(FILE *cardgenStream) {
    ex_list_int cardgenValue = difference(((ex_list_int){NULL, 0}), ((ex_list_int){(int64_t[]){INT64_C(3), INT64_C(2), INT64_C(5)}, 3}));
    fputs("{\"v\":", cardgenStream);
    emit1(cardgenStream, cardgenValue);
    fputc('}', cardgenStream);
}
static void case33(FILE *cardgenStream) {
    ex_list_int cardgenValue = difference(((ex_list_int){(int64_t[]){INT64_C(1), INT64_C(2), INT64_C(3), INT64_C(4)}, 4}), ((ex_list_int){NULL, 0}));
    fputs("{\"v\":", cardgenStream);
    emit1(cardgenStream, cardgenValue);
    fputc('}', cardgenStream);
}
static void case34(FILE *cardgenStream) {
    ex_list_int cardgenValue = difference(((ex_list_int){(int64_t[]){INT64_C(3), INT64_C(2), INT64_C(1)}, 3}), ((ex_list_int){(int64_t[]){INT64_C(2), INT64_C(4)}, 2}));
    fputs("{\"v\":", cardgenStream);
    emit1(cardgenStream, cardgenValue);
    fputc('}', cardgenStream);
}
static void case35(FILE *cardgenStream) {
    ex_list_int cardgenValue = difference(((ex_list_int){(int64_t[]){INT64_C(1), INT64_C(1)}, 2}), ((ex_list_int){(int64_t[]){INT64_C(1)}, 1}));
    fputs("{\"v\":", cardgenStream);
    emit1(cardgenStream, cardgenValue);
    fputc('}', cardgenStream);
}
static void case36(FILE *cardgenStream) {
    ex_list_int cardgenValue = union_of(((ex_list_int){NULL, 0}), ((ex_list_int){NULL, 0}));
    fputs("{\"v\":", cardgenStream);
    emit1(cardgenStream, cardgenValue);
    fputc('}', cardgenStream);
}
static void case37(FILE *cardgenStream) {
    ex_list_int cardgenValue = union_of(((ex_list_int){NULL, 0}), ((ex_list_int){(int64_t[]){INT64_C(2)}, 1}));
    fputs("{\"v\":", cardgenStream);
    emit1(cardgenStream, cardgenValue);
    fputc('}', cardgenStream);
}
static void case38(FILE *cardgenStream) {
    ex_list_int cardgenValue = union_of(((ex_list_int){(int64_t[]){INT64_C(1), INT64_C(3)}, 2}), ((ex_list_int){NULL, 0}));
    fputs("{\"v\":", cardgenStream);
    emit1(cardgenStream, cardgenValue);
    fputc('}', cardgenStream);
}
static void case39(FILE *cardgenStream) {
    ex_list_int cardgenValue = union_of(((ex_list_int){(int64_t[]){INT64_C(1), INT64_C(3)}, 2}), ((ex_list_int){(int64_t[]){INT64_C(2), INT64_C(3)}, 2}));
    fputs("{\"v\":", cardgenStream);
    emit1(cardgenStream, cardgenValue);
    fputc('}', cardgenStream);
}

static const struct { const char *id; void (*run)(FILE *); } cases[] = {
    {"p001", case0},
    {"p002", case1},
    {"p003", case2},
    {"p004", case3},
    {"p005", case4},
    {"p006", case5},
    {"p007", case6},
    {"p008", case7},
    {"p009", case8},
    {"p010", case9},
    {"p011", case10},
    {"p012", case11},
    {"p013", case12},
    {"p014", case13},
    {"p015", case14},
    {"p016", case15},
    {"p017", case16},
    {"p018", case17},
    {"p019", case18},
    {"p020", case19},
    {"p021", case20},
    {"p022", case21},
    {"p023", case22},
    {"p024", case23},
    {"p025", case24},
    {"p026", case25},
    {"p027", case26},
    {"p028", case27},
    {"p029", case28},
    {"p030", case29},
    {"p031", case30},
    {"p032", case31},
    {"p033", case32},
    {"p034", case33},
    {"p035", case34},
    {"p036", case35},
    {"p037", case36},
    {"p038", case37},
    {"p039", case38},
    {"p040", case39},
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
