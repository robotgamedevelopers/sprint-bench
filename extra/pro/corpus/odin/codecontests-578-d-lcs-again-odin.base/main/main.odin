// canary: sprint-corpus-e0f02f9f-143f-4581-98f2-f63070d7f5f0
package main

import "core:os"

main :: proc() {
	buf: [65536]u8
	n, err := os.read(os.stdin, buf[:])
	_, _ = n, err
	// TODO: read all of standard input (loop until 0), solve, and print the answer
}
