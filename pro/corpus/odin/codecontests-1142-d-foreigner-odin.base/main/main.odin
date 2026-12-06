// canary: sprint-corpus-23b62bd4-915c-4b1f-9219-c3f4b5959ab0
package main

import "core:os"

main :: proc() {
	buf: [65536]u8
	n, err := os.read(os.stdin, buf[:])
	_, _ = n, err
	// TODO: read all of standard input (loop until 0), solve, and print the answer
}
