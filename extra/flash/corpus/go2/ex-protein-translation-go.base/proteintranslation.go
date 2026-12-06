// canary: sprint-corpus-cf5b135f-85e8-4146-9433-822ee15aa867

// Package proteintranslation solves Protein Translation.
package proteintranslation

// Proteins: the proteins of an RNA strand, read three letters (a codon) at a time from the start: AUG Methionine; UUU, UUC Phenylalanine; UUA, UUG Leucine; UCU, UCC, UCA, UCG Serine; UAU, UAC Tyrosine; UGU, UGC Cysteine; UGG Tryptophan; UAA, UAG, UGA STOP. Translation ends at the first STOP codon (which is not output) or at the end of the strand; an error when a codon read before that is not in the table, including an incomplete codon at the end
func Proteins(strand string) ([]string, error) {
	panic("not implemented")
}
