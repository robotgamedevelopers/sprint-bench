// canary: sprint-corpus-14b74c47-a352-4b2b-920c-e4ac82500709
// Copyright 2015 The Go Authors. All rights reserved.
// Use of this source code is governed by a BSD-style
// license that can be found in the LICENSE file.

//go:build aix || darwin || dragonfly || freebsd || linux || netbsd || openbsd || solaris || zos

package unix

const (
	R_OK = 0x4
	W_OK = 0x2
	X_OK = 0x1
)
