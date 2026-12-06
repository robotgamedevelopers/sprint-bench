---
family: corpus
slot: codecontests-1433-g-reducing-delivery-cost-rust
language: rust2
corpus_language: rust
revision: 1
base: 86eec54f54675947aec02a15e17c658c02651284
base_files_sha256: bd3ae1cf6a268884b1cb5721385a455fad455e63f706eb78ad7434f1a80a01eb
cases_sha256: 960793bb8ad0c83dd1ae3b533e0c87df2c00f09665c24924e323513f51e3a74b
owned: main.rs
licence: CC-BY-4.0
notice: extra/flash/corpus/rust2/codecontests-1433-g-reducing-delivery-cost-rust.base/NOTICE.md
---
tier: heavy
PATHS: main.rs
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=rust2 source=codecontests/1433-g-reducing-delivery-cost kind=spec-impl

# Reducing Delivery Cost (Rust)

## The task

You are a mayor of Berlyatov. There are n districts and m two-way roads between them. The i-th road connects districts x_i and y_i. The cost of travelling along this road is w_i. There is some path between each pair of districts, so the city is connected.

There are k delivery routes in Berlyatov. The i-th route is going from the district a_i to the district b_i. There is one courier on each route and the courier will always choose the cheapest (minimum by total cost) path from the district a_i to the district b_i to deliver products.

The route can go from the district to itself, some couriers routes can coincide (and you have to count them independently).

You can make at most one road to have cost zero (i.e. you choose at most one road and change its cost with 0).

Let d(x, y) be the cheapest cost of travel between districts x and y.

Your task is to find the minimum total courier routes cost you can achieve, if you optimally select the some road and change its cost with 0. In other words, you have to find the minimum possible value of ∑_{i = 1}^{k} d(a_i, b_i) after applying the operation described above optimally.

Input

The first line of the input contains three integers n, m and k (2 ≤ n ≤ 1000; n - 1 ≤ m ≤ min(1000, (n(n-1))/(2)); 1 ≤ k ≤ 1000) — the number of districts, the number of roads and the number of courier routes.

The next m lines describe roads. The i-th road is given as three integers x_i, y_i and w_i (1 ≤ x_i, y_i ≤ n; x_i ≠ y_i; 1 ≤ w_i ≤ 1000), where x_i and y_i are districts the i-th road connects and w_i is its cost. It is guaranteed that there is some path between each pair of districts, so the city is connected. It is also guaranteed that there is at most one road between each pair of districts.

The next k lines describe courier routes. The i-th route is given as two integers a_i and b_i (1 ≤ a_i, b_i ≤ n) — the districts of the i-th route. The route can go from the district to itself, some couriers routes can coincide (and you have to count them independently).

Output

Print one integer — the minimum total courier routes cost you can achieve (i.e. the minimum value ∑_{i=1}^{k} d(a_i, b_i), where d(x, y) is the cheapest cost of travel between districts x and y) if you can make some (at most one) road cost zero.

Examples

Input


6 5 2
1 2 5
2 3 7
2 4 4
4 5 2
4 6 8
1 6
5 3


Output


22


Input


5 5 4
1 2 5
2 3 4
1 4 3
4 3 7
3 5 2
1 5
1 3
3 3
1 5


Output


13

Note

The picture corresponding to the first example:

<image>

There, you can choose either the road (2, 4) or the road (4, 6). Both options lead to the total cost 22.

The picture corresponding to the second example:

<image>

There, you can choose the road (3, 4). This leads to the total cost 13.

## Interface

Write the whole program in `main.rs` (Rust 1.98, edition 2021 (rustc, no crates), standard library only). It reads the input from standard input and writes the answer to standard output.
The output is compared as whitespace-separated tokens.
The source's time limit is 1000 ms per test (C speed); the check allows more and reports an overrun as a timeout. Use an algorithm that fits the limits in the statement.
Exit with status 0. Print nothing but the answer.

## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver () on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from deepmind/code_contests `train split, problem 1433_G. Reducing Delivery Cost` at `802411c3010c` (CC-BY-4.0, CodeContests, DeepMind (Li et al., "Competition-level code generation with AlphaCode", Science 378:1092, 2022), CC BY 4.0, https://github.com/google-deepmind/code_contests. Problem originally from Codeforces (https://codeforces.com/problemset/problem/1433/G), via codeforces-or-description2code.); see `NOTICE.md`.
