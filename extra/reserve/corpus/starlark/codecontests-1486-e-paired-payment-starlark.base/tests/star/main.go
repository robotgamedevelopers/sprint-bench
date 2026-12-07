// canary: sprint-corpus-5c20aca4-ebff-4fa7-9ad5-8b5ca5157348
// starhost runs one Starlark program (go.starlark.net, the pin in go.mod) as a
// stdio program: the predeclared string `input` holds the whole of standard
// input, print() writes its line to standard output, and an uncaught error or
// fail() exits 1 with the message on standard error.
//
//	starhost FILE
package main

import (
	"bufio"
	"fmt"
	"io"
	"os"

	"go.starlark.net/starlark"
	"go.starlark.net/syntax"
)

func main() {
	if len(os.Args) != 2 {
		fmt.Fprintln(os.Stderr, "usage: starhost FILE")
		os.Exit(2)
	}
	in, err := io.ReadAll(os.Stdin)
	if err != nil {
		fmt.Fprintln(os.Stderr, err)
		os.Exit(1)
	}
	out := bufio.NewWriter(os.Stdout)
	defer out.Flush()
	thread := &starlark.Thread{Name: "main", Print: func(_ *starlark.Thread, msg string) {
		out.WriteString(msg)
		out.WriteByte('\n')
	}}
	opts := &syntax.FileOptions{While: true, Recursion: true, TopLevelControl: true, GlobalReassign: true, Set: true}
	pre := starlark.StringDict{"input": starlark.String(in)}
	if _, err := starlark.ExecFileOptions(opts, thread, os.Args[1], nil, pre); err != nil {
		out.Flush()
		if e, ok := err.(*starlark.EvalError); ok {
			fmt.Fprintln(os.Stderr, e.Backtrace())
		} else {
			fmt.Fprintln(os.Stderr, err)
		}
		os.Exit(1)
	}
}
