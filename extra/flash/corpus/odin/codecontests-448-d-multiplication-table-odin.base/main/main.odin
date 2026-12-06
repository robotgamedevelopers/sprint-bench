// canary: sprint-corpus-5206f739-01d9-4ac6-9ae5-5fb265dac3d6
package main

import "core:os"

main :: proc() {
	buf: [65536]u8
	n, err := os.read(os.stdin, buf[:])
	_, _ = n, err
	// TODO: read all of standard input (loop until 0), solve, and print the answer
}
