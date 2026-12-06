// canary: sprint-corpus-dfd6e7cd-d6b1-4638-925c-bdae4a956e16
package main

import "core:os"

main :: proc() {
	buf: [65536]u8
	n, err := os.read(os.stdin, buf[:])
	_, _ = n, err
	// TODO: read all of standard input (loop until 0), solve, and print the answer
}
