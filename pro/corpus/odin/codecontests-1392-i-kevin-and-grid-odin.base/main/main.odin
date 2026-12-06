// canary: sprint-corpus-4a44b24c-54d5-4cf0-9ce6-ab3de936caa4
package main

import "core:os"

main :: proc() {
	buf: [65536]u8
	n, err := os.read(os.stdin, buf[:])
	_, _ = n, err
	// TODO: read all of standard input (loop until 0), solve, and print the answer
}
