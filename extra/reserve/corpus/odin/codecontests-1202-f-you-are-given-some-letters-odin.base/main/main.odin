// canary: sprint-corpus-ff44b8d6-bb50-4dbc-9259-c28b49a16a75
package main

import "core:os"

main :: proc() {
	buf: [65536]u8
	n, err := os.read(os.stdin, buf[:])
	_, _ = n, err
	// TODO: read all of standard input (loop until 0), solve, and print the answer
}
