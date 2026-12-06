// canary: sprint-corpus-17bf19c6-e67f-4c48-98bb-71c8e16416eb
package main

import "core:os"

main :: proc() {
	buf: [65536]u8
	n, err := os.read(os.stdin, buf[:])
	_, _ = n, err
	// TODO: read all of standard input (loop until 0), solve, and print the answer
}
