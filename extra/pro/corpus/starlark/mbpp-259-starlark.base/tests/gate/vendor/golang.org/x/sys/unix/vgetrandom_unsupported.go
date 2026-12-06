// canary: sprint-corpus-2669cd9e-b788-4bf3-97a8-57c2b564d3f5
// Copyright 2024 The Go Authors. All rights reserved.
// Use of this source code is governed by a BSD-style
// license that can be found in the LICENSE file.

//go:build !linux || !go1.24

package unix

func vgetrandom(p []byte, flags uint32) (ret int, supported bool) {
	return -1, false
}
