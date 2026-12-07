// canary: sprint-corpus-8191145c-c5ab-4a1c-985d-d5e1aa6e0f07
package main

import "core:os"

main :: proc() {
	buf: [65536]u8
	n, err := os.read(os.stdin, buf[:])
	_, _ = n, err
	// TODO: read all of standard input (loop until 0), solve, and print the answer
}
