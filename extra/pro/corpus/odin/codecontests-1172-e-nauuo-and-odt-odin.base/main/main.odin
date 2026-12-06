// canary: sprint-corpus-19d6c2db-43b2-482e-9e48-bd34bf45994c
package main

import "core:os"

main :: proc() {
	buf: [65536]u8
	n, err := os.read(os.stdin, buf[:])
	_, _ = n, err
	// TODO: read all of standard input (loop until 0), solve, and print the answer
}
