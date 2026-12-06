// canary: sprint-corpus-d0a69f06-ecbc-435e-95cf-bd939112eaf5
package main

import "core:os"

main :: proc() {
	buf: [65536]u8
	n, err := os.read(os.stdin, buf[:])
	_, _ = n, err
	// TODO: read all of standard input (loop until 0), solve, and print the answer
}
