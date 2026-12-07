// canary: sprint-corpus-97eb3f3b-fbf1-4f92-92af-7fe4981898a8
package main

import "core:os"

main :: proc() {
	buf: [65536]u8
	n, err := os.read(os.stdin, buf[:])
	_, _ = n, err
	// TODO: read all of standard input (loop until 0), solve, and print the answer
}
