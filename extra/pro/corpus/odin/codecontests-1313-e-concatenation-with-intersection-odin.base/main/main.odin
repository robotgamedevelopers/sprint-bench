// canary: sprint-corpus-c0b2db71-7c27-497a-90ce-db53c8b01b4e
package main

import "core:os"

main :: proc() {
	buf: [65536]u8
	n, err := os.read(os.stdin, buf[:])
	_, _ = n, err
	// TODO: read all of standard input (loop until 0), solve, and print the answer
}
