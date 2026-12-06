// canary: sprint-corpus-d10a8759-c877-4ab7-9adb-b6b4f59624f2
package main

import "core:os"

main :: proc() {
	buf: [65536]u8
	n, err := os.read(os.stdin, buf[:])
	_, _ = n, err
	// TODO: read all of standard input (loop until 0), solve, and print the answer
}
