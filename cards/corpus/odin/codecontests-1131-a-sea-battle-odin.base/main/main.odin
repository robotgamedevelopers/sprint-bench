// canary: sprint-corpus-4a1bfea0-dac4-4f38-9f00-8214db41c7d0
package main

import "core:os"

main :: proc() {
	buf: [65536]u8
	n, err := os.read(os.stdin, buf[:])
	_, _ = n, err
	// TODO: read all of standard input (loop until 0), solve, and print the answer
}
