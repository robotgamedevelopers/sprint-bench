// canary: sprint-corpus-d3ae7d2f-c58f-47fa-9fee-ac0af247a8a3
package main

import "core:os"

main :: proc() {
	buf: [65536]u8
	n, err := os.read(os.stdin, buf[:])
	_, _ = n, err
	// TODO: read all of standard input (loop until 0), solve, and print the answer
}
