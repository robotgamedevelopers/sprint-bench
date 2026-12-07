// canary: sprint-corpus-9aee4174-5950-4f35-97f2-6b4f1410ae14
package main

import "core:os"

main :: proc() {
	buf: [65536]u8
	n, err := os.read(os.stdin, buf[:])
	_, _ = n, err
	// TODO: read all of standard input (loop until 0), solve, and print the answer
}
