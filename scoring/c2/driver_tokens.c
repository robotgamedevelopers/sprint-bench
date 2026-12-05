/* Compiled as C11 or C++20. The slot owns the reply until we copy it to stdout. */
#include <stddef.h>
#include <stdio.h>
#include <stdlib.h>
#include SLOT_HEADER

/* The slot was called and failed: it threw (C++ only; a C crash is a signal, a hold), or
   gave no reply or one that is not printable ASCII. A completed observation: one reply the
   scorer reads as a named mismatch (tools/compare_cases.py SOLVER_FAULTS), never a
   missing reply. */
static int solver_fault(const char *kind) {
    return printf("refuse solver_%s\n", kind) > 0 ? 0 : 1;
}

int main(int argc, char **argv) {
    if (argc < 2) return 1;
    const char **tokens = (const char **)calloc((size_t)argc, sizeof(*tokens));
    if (!tokens) return 1;
    for (int i = 1; i < argc; ++i) tokens[i - 1] = argv[i];

    size_t length = 0;
    const char *reply = NULL;
#ifdef __cplusplus
    try {
        reply = SLOT_RUN(argc - 1, tokens, &length);
    } catch (...) {
        return solver_fault("exception");
    }
#else
    reply = SLOT_RUN(argc - 1, tokens, &length);
#endif
    if (!reply || !length) return solver_fault("wrong_shape");
    for (size_t i = 0; i < length; ++i) {
        const unsigned char ch = (unsigned char)reply[i];
        if (ch < 32 || ch > 126) return solver_fault("wrong_shape");
    }
    const int ok = fwrite(reply, 1, length, stdout) == length && putchar('\n') != EOF;
    free(tokens);
    return ok ? 0 : 1;
}
