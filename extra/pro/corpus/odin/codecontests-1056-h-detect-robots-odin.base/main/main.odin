// canary: sprint-corpus-d9ed41fa-d0ea-44b8-94e9-8183bdae7694
package main

import "core:os"

main :: proc() {
	buf: [65536]u8
	n, err := os.read(os.stdin, buf[:])
	_, _ = n, err
	// TODO: read all of standard input (loop until 0), solve, and print the answer
}
