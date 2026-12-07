// canary: sprint-corpus-51d54df3-d45b-4a0e-9335-6fb0ec01452f
package main

import "core:os"

main :: proc() {
	buf: [65536]u8
	n, err := os.read(os.stdin, buf[:])
	_, _ = n, err
	// TODO: read all of standard input (loop until 0), solve, and print the answer
}
