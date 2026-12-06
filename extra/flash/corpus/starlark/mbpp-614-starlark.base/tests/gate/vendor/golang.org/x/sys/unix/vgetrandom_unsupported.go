// canary: sprint-corpus-b790aa77-a30d-4f91-989c-09c17f115b2e
// Copyright 2024 The Go Authors. All rights reserved.
// Use of this source code is governed by a BSD-style
// license that can be found in the LICENSE file.

//go:build !linux || !go1.24

package unix

func vgetrandom(p []byte, flags uint32) (ret int, supported bool) {
	return -1, false
}
