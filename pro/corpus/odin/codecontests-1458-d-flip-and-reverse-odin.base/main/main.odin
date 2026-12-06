// canary: sprint-corpus-5289e8e7-f2ef-441c-9768-fdba7b5ba74d
package main

import "core:os"

main :: proc() {
	buf: [65536]u8
	n, err := os.read(os.stdin, buf[:])
	_, _ = n, err
	// TODO: read all of standard input (loop until 0), solve, and print the answer
}
