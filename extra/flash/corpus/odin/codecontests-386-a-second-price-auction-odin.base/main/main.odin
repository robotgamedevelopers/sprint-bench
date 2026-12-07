// canary: sprint-corpus-83b48b4a-38ca-4434-9ef2-4e2f52d0ef17
package main

import "core:os"

main :: proc() {
	buf: [65536]u8
	n, err := os.read(os.stdin, buf[:])
	_, _ = n, err
	// TODO: read all of standard input (loop until 0), solve, and print the answer
}
