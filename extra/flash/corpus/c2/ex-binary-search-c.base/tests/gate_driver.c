// canary: sprint-corpus-43646b3a-1aa1-4aa6-991b-174bd067c919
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

#include "../binary_search.h"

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

static void case0(FILE *cardgenStream) {
    int64_t cardgenValue;
    memset(&cardgenValue, 0, sizeof cardgenValue);
    if (!find(((ex_list_int){(int64_t[]){INT64_C(6)}, 1}), INT64_C(6), &cardgenValue)) { fputs("{\"e\":1}", cardgenStream); return; }
    fputs("{\"v\":", cardgenStream);
    emit0(cardgenStream, cardgenValue);
    fputc('}', cardgenStream);
}
static void case1(FILE *cardgenStream) {
    int64_t cardgenValue;
    memset(&cardgenValue, 0, sizeof cardgenValue);
    if (!find(((ex_list_int){(int64_t[]){INT64_C(1), INT64_C(3), INT64_C(4), INT64_C(6), INT64_C(8), INT64_C(9), INT64_C(11)}, 7}), INT64_C(6), &cardgenValue)) { fputs("{\"e\":1}", cardgenStream); return; }
    fputs("{\"v\":", cardgenStream);
    emit0(cardgenStream, cardgenValue);
    fputc('}', cardgenStream);
}
static void case2(FILE *cardgenStream) {
    int64_t cardgenValue;
    memset(&cardgenValue, 0, sizeof cardgenValue);
    if (!find(((ex_list_int){(int64_t[]){INT64_C(1), INT64_C(3), INT64_C(4), INT64_C(6), INT64_C(8), INT64_C(9), INT64_C(11)}, 7}), INT64_C(1), &cardgenValue)) { fputs("{\"e\":1}", cardgenStream); return; }
    fputs("{\"v\":", cardgenStream);
    emit0(cardgenStream, cardgenValue);
    fputc('}', cardgenStream);
}
static void case3(FILE *cardgenStream) {
    int64_t cardgenValue;
    memset(&cardgenValue, 0, sizeof cardgenValue);
    if (!find(((ex_list_int){(int64_t[]){INT64_C(1), INT64_C(3), INT64_C(4), INT64_C(6), INT64_C(8), INT64_C(9), INT64_C(11)}, 7}), INT64_C(11), &cardgenValue)) { fputs("{\"e\":1}", cardgenStream); return; }
    fputs("{\"v\":", cardgenStream);
    emit0(cardgenStream, cardgenValue);
    fputc('}', cardgenStream);
}
static void case4(FILE *cardgenStream) {
    int64_t cardgenValue;
    memset(&cardgenValue, 0, sizeof cardgenValue);
    if (!find(((ex_list_int){(int64_t[]){INT64_C(1), INT64_C(3), INT64_C(5), INT64_C(8), INT64_C(13), INT64_C(21), INT64_C(34), INT64_C(55), INT64_C(89), INT64_C(144), INT64_C(233), INT64_C(377), INT64_C(634)}, 13}), INT64_C(144), &cardgenValue)) { fputs("{\"e\":1}", cardgenStream); return; }
    fputs("{\"v\":", cardgenStream);
    emit0(cardgenStream, cardgenValue);
    fputc('}', cardgenStream);
}
static void case5(FILE *cardgenStream) {
    int64_t cardgenValue;
    memset(&cardgenValue, 0, sizeof cardgenValue);
    if (!find(((ex_list_int){(int64_t[]){INT64_C(1), INT64_C(3), INT64_C(5), INT64_C(8), INT64_C(13), INT64_C(21), INT64_C(34), INT64_C(55), INT64_C(89), INT64_C(144), INT64_C(233), INT64_C(377)}, 12}), INT64_C(21), &cardgenValue)) { fputs("{\"e\":1}", cardgenStream); return; }
    fputs("{\"v\":", cardgenStream);
    emit0(cardgenStream, cardgenValue);
    fputc('}', cardgenStream);
}
static void case6(FILE *cardgenStream) {
    int64_t cardgenValue;
    memset(&cardgenValue, 0, sizeof cardgenValue);
    if (!find(((ex_list_int){(int64_t[]){INT64_C(1), INT64_C(3), INT64_C(4), INT64_C(6), INT64_C(8), INT64_C(9), INT64_C(11)}, 7}), INT64_C(7), &cardgenValue)) { fputs("{\"e\":1}", cardgenStream); return; }
    fputs("{\"v\":", cardgenStream);
    emit0(cardgenStream, cardgenValue);
    fputc('}', cardgenStream);
}
static void case7(FILE *cardgenStream) {
    int64_t cardgenValue;
    memset(&cardgenValue, 0, sizeof cardgenValue);
    if (!find(((ex_list_int){(int64_t[]){INT64_C(1), INT64_C(3), INT64_C(4), INT64_C(6), INT64_C(8), INT64_C(9), INT64_C(11)}, 7}), INT64_C(0), &cardgenValue)) { fputs("{\"e\":1}", cardgenStream); return; }
    fputs("{\"v\":", cardgenStream);
    emit0(cardgenStream, cardgenValue);
    fputc('}', cardgenStream);
}
static void case8(FILE *cardgenStream) {
    int64_t cardgenValue;
    memset(&cardgenValue, 0, sizeof cardgenValue);
    if (!find(((ex_list_int){(int64_t[]){INT64_C(1), INT64_C(3), INT64_C(4), INT64_C(6), INT64_C(8), INT64_C(9), INT64_C(11)}, 7}), INT64_C(13), &cardgenValue)) { fputs("{\"e\":1}", cardgenStream); return; }
    fputs("{\"v\":", cardgenStream);
    emit0(cardgenStream, cardgenValue);
    fputc('}', cardgenStream);
}
static void case9(FILE *cardgenStream) {
    int64_t cardgenValue;
    memset(&cardgenValue, 0, sizeof cardgenValue);
    if (!find(((ex_list_int){NULL, 0}), INT64_C(1), &cardgenValue)) { fputs("{\"e\":1}", cardgenStream); return; }
    fputs("{\"v\":", cardgenStream);
    emit0(cardgenStream, cardgenValue);
    fputc('}', cardgenStream);
}
static void case10(FILE *cardgenStream) {
    int64_t cardgenValue;
    memset(&cardgenValue, 0, sizeof cardgenValue);
    if (!find(((ex_list_int){(int64_t[]){INT64_C(1), INT64_C(2)}, 2}), INT64_C(0), &cardgenValue)) { fputs("{\"e\":1}", cardgenStream); return; }
    fputs("{\"v\":", cardgenStream);
    emit0(cardgenStream, cardgenValue);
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
