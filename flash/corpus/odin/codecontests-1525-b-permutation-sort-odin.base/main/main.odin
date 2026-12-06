// canary: sprint-corpus-1f7ddc46-a3f4-4222-909c-a3ae20fdfde5
package main

import "core:os"

main :: proc() {
	buf: [65536]u8
	n, err := os.read(os.stdin, buf[:])
	_, _ = n, err
	// TODO: read all of standard input (loop until 0), solve, and print the answer
}
