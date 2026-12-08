// canary: sprint-corpus-a0eddff1-d1a9-46d7-91d4-9281761dcd61
package main

import "core:os"

main :: proc() {
	buf: [65536]u8
	n, err := os.read(os.stdin, buf[:])
	_, _ = n, err
	// TODO: read all of standard input (loop until 0), solve, and print the answer
}
