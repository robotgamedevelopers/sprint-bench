// canary: sprint-corpus-9c8cb02f-1402-4a62-9cac-16b8aba23c5d
package main

import "core:os"

main :: proc() {
	buf: [65536]u8
	n, err := os.read(os.stdin, buf[:])
	_, _ = n, err
	// TODO: read all of standard input (loop until 0), solve, and print the answer
}
