// canary: sprint-corpus-f831869b-8bb4-47d9-9b06-48d31c9059f9
package main

import "core:os"

main :: proc() {
	buf: [65536]u8
	n, err := os.read(os.stdin, buf[:])
	_, _ = n, err
	// TODO: read all of standard input (loop until 0), solve, and print the answer
}
