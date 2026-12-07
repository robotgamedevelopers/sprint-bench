// canary: sprint-corpus-66d56ae3-c5c1-4fb6-9646-442e55fe753c
package main

import "core:os"

main :: proc() {
	buf: [65536]u8
	n, err := os.read(os.stdin, buf[:])
	_, _ = n, err
	// TODO: read all of standard input (loop until 0), solve, and print the answer
}
