// canary: sprint-corpus-ad5fff65-92c8-4fa4-941a-a54e1d1c1858
package main

import "core:os"

main :: proc() {
	buf: [65536]u8
	n, err := os.read(os.stdin, buf[:])
	_, _ = n, err
	// TODO: read all of standard input (loop until 0), solve, and print the answer
}
