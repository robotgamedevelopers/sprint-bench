---
family: corpus
slot: sprint-original-orientation-prefix-moo
language: moo2
corpus_language: moo
revision: 1
base: 02de2b1ef2db572618551f24e227637283487c3f
base_files_sha256: 255966f50726b4d2e5fe712ac99e2a54dbb0fa3597af6362ab9e317aee7d791e
cases_sha256: 223c36a302392f1104c7f0d8045229385679d1915cfb1ca008c9aa9498ab7f62
owned: main.moo
licence: CC-BY-4.0
notice: extra/reserve/corpus/moo2/sprint-original-orientation-prefix-moo.base/NOTICE.md
---
tier: beyond
PATHS: main.moo
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=moo2 source=sprint-original/orientation-prefix kind=spec-impl

# Orientation Prefix and Forced Cuts (Moo)

A rail planner must permanently choose one direction for each link in an undirected network. A demand (s,t) requires a directed route from s to t. A zero-edge route is allowed when s=t. Demands arrive in a fixed order. You may inspect the whole input before deciding any directions.

Find K, the largest number of initial demands that one orientation can satisfy simultaneously. A bridge is a link whose deletion increases the number of connected components in the original undirected network. Among all orientations satisfying the first K demands, let F count the bridges directed the same way in every such orientation.

Report an obstruction W for demand K+1. If K equals Q, W is 0. If the endpoints of demand K+1 lie in different undirected connected components, W is -1. Otherwise consider bridges whose removal separates those endpoints. A route for K+1 would have to cross each such bridge from the start side to the destination side. Return the smallest 1-based input index of a bridge that all orientations satisfying the first K demands direct the opposite way. Such a bridge exists whenever this third case applies.

Input

The first line contains N M Q (1 <= N <= 100000, 0 <= M <= 100000, 1 <= Q <= 100000). The next M lines each contain the two different endpoints of a link. The graph is simple, may be disconnected, and vertices are numbered 1 through N. The final Q lines each contain s and t in that range. Repeated demands are allowed. Input order gives bridge indices from 1 through M.

Output

Print K F W as three decimal integers on one line.

## Interface

Write the whole Moo program in `main.moo`. It receives the complete input as one program vararg containing lower-case hexadecimal bytes. Print the answer to standard output. The judge compares whitespace-separated tokens. Use only the standard library. Edit only the file listed in PATHS.

## Checking

Run `python3 tests/check.py` to check the published examples.

## Source

CodeContests, DeepMind (Li et al., "Competition-level code generation with AlphaCode", Science 378:1092, 2022), CC BY 4.0, https://github.com/google-deepmind/code_contests. Problem originally from Codeforces (https://codeforces.com/problemset/problem/555/E), via codeforces-or-description2code. New task and original examples by Sprint Bench contributors. Source-record SHA-256 f64e0837a68e17a58434483c3918846226afa24ee0dc56ae3bfe6853cf866ccf. See `NOTICE.md`.
