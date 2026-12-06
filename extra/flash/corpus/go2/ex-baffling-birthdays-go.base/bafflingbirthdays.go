// canary: sprint-corpus-d4531499-e527-47dd-9b5e-66f4b806c542

// Package bafflingbirthdays solves Baffling Birthdays.
package bafflingbirthdays

// SharedBirthday: whether at least two of the birthdates (each "YYYY-MM-DD", a valid date, never February 29) fall on the same birthday, i.e. the same month and day in any year
func SharedBirthday(birthdates []string) bool {
	panic("not implemented")
}

// EstimatedProbabilityOfSharedBirthday: the probability, in percent (0 to 100), that at least two of group_size people (group_size >= 1) share a birthday, with 365 equally likely birthdays and no leap days: compute it exactly, 100 * (1 - (365/365) * (364/365) * ... * ((365 - group_size + 1)/365)), not by random simulation; compared to within 0.001
func EstimatedProbabilityOfSharedBirthday(groupSize int) float64 {
	panic("not implemented")
}
