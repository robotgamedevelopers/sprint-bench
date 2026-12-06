// canary: sprint-corpus-a3e97d00-6f85-4c81-9de8-1d00516410e2
package main

import "core:os"

main :: proc() {
	buf: [65536]u8
	n, err := os.read(os.stdin, buf[:])
	_, _ = n, err
	// TODO: read all of standard input (loop until 0), solve, and print the answer
}
