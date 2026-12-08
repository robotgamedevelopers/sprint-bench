// canary: sprint-corpus-60fb8dc7-67d6-4508-96a2-bd033c8cf26a
package main

import "core:os"

main :: proc() {
	buf: [65536]u8
	n, err := os.read(os.stdin, buf[:])
	_, _ = n, err
	// TODO: read all of standard input (loop until 0), solve, and print the answer
}
