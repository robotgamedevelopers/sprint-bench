// canary: sprint-corpus-a1d6a059-e750-4ede-92c4-c1669436dd2c
package main

import "core:os"

main :: proc() {
	buf: [65536]u8
	n, err := os.read(os.stdin, buf[:])
	_, _ = n, err
	// TODO: read all of standard input (loop until 0), solve, and print the answer
}
