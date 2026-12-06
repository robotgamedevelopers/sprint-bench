// canary: sprint-corpus-dce55c28-bfda-44ff-9bd9-510f89c94af1
package main

import "core:os"

main :: proc() {
	buf: [65536]u8
	n, err := os.read(os.stdin, buf[:])
	_, _ = n, err
	// TODO: read all of standard input (loop until 0), solve, and print the answer
}
