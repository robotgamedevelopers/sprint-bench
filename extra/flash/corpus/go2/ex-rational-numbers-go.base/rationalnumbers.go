// canary: sprint-corpus-c9585eb5-89de-41b4-9444-810f4a32774f

// Package rationalnumbers solves Rational Numbers.
package rationalnumbers

// Add: A rational number is a list<int> [numerator, denominator] with a non-zero denominator; an argument need not be in lowest terms. Every rational result is reduced: numerator and denominator share no factor above 1, the denominator is positive, and zero is [0, 1]. r1 + r2
func Add(r1 []int, r2 []int) []int {
	panic("not implemented")
}

// Sub: A rational number is a list<int> [numerator, denominator] with a non-zero denominator; an argument need not be in lowest terms. Every rational result is reduced: numerator and denominator share no factor above 1, the denominator is positive, and zero is [0, 1]. r1 - r2
func Sub(r1 []int, r2 []int) []int {
	panic("not implemented")
}

// Mul: A rational number is a list<int> [numerator, denominator] with a non-zero denominator; an argument need not be in lowest terms. Every rational result is reduced: numerator and denominator share no factor above 1, the denominator is positive, and zero is [0, 1]. r1 * r2
func Mul(r1 []int, r2 []int) []int {
	panic("not implemented")
}

// Divide: A rational number is a list<int> [numerator, denominator] with a non-zero denominator; an argument need not be in lowest terms. Every rational result is reduced: numerator and denominator share no factor above 1, the denominator is positive, and zero is [0, 1]. r1 / r2 (r2 is never zero)
func Divide(r1 []int, r2 []int) []int {
	panic("not implemented")
}

// Absolute: A rational number is a list<int> [numerator, denominator] with a non-zero denominator; an argument need not be in lowest terms. Every rational result is reduced: numerator and denominator share no factor above 1, the denominator is positive, and zero is [0, 1]. the absolute value of r
func Absolute(r []int) []int {
	panic("not implemented")
}

// ExpRational: A rational number is a list<int> [numerator, denominator] with a non-zero denominator; an argument need not be in lowest terms. Every rational result is reduced: numerator and denominator share no factor above 1, the denominator is positive, and zero is [0, 1]. r raised to the integer power n (n may be zero or negative: r^-m is 1/r^m; r is never zero when n is negative; anything to the power 0 is [1, 1])
func ExpRational(r []int, n int) []int {
	panic("not implemented")
}

// ExpReal: A rational number is a list<int> [numerator, denominator] with a non-zero denominator; an argument need not be in lowest terms. Every rational result is reduced: numerator and denominator share no factor above 1, the denominator is positive, and zero is [0, 1]. the real number x (x > 0) raised to the rational power r, i.e. the (denominator)th root of x^numerator; compared to within 1e-6 (absolute or relative)
func ExpReal(x int, r []int) float64 {
	panic("not implemented")
}

// Reduce: A rational number is a list<int> [numerator, denominator] with a non-zero denominator; an argument need not be in lowest terms. Every rational result is reduced: numerator and denominator share no factor above 1, the denominator is positive, and zero is [0, 1]. r in lowest terms
func Reduce(r []int) []int {
	panic("not implemented")
}
