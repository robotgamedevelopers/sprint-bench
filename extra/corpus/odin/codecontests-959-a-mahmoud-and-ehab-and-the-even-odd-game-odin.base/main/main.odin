// canary: sprint-corpus-1547c3cc-44d7-4f2c-9995-ab9b7bc90fc9
package main

import "core:os"

main :: proc() {
	buf: [65536]u8
	n, err := os.read(os.stdin, buf[:])
	_, _ = n, err
	// TODO: read all of standard input (loop until 0), solve, and print the answer
}
