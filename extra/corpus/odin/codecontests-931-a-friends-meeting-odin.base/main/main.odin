// canary: sprint-corpus-e64f5e14-f4b8-4cdd-97f8-13319fb42ab1
package main

import "core:os"

main :: proc() {
	buf: [65536]u8
	n, err := os.read(os.stdin, buf[:])
	_, _ = n, err
	// TODO: read all of standard input (loop until 0), solve, and print the answer
}
