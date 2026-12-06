// canary: sprint-corpus-0dd8883b-5f96-4192-90b9-e116b4096b42
package main

import "core:os"

main :: proc() {
	buf: [65536]u8
	n, err := os.read(os.stdin, buf[:])
	_, _ = n, err
	// TODO: read all of standard input (loop until 0), solve, and print the answer
}
