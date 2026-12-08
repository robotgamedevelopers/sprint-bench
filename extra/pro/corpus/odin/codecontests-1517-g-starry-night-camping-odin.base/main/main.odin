// canary: sprint-corpus-f3db1ff4-c5c6-4278-90df-98e8c0cc1698
package main

import "core:os"

main :: proc() {
	buf: [65536]u8
	n, err := os.read(os.stdin, buf[:])
	_, _ = n, err
	// TODO: read all of standard input (loop until 0), solve, and print the answer
}
