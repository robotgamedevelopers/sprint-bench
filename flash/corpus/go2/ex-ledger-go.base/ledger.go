// canary: sprint-corpus-2b6a767c-1333-46ff-97fa-85aa40a8b3c9

// Package ledger solves Ledger.
package ledger

// FormatEntries: the ledger table, one string per line. Entry i has date dates[i] (YYYY-MM-DD), description descriptions[i] (ASCII) and change changes[i] in cents; currency is "USD" (symbol $) or "EUR" (symbol €, the euro sign U+20AC, one character, three bytes in UTF-8), locale is "en_US" or "nl_NL". Line 1 is the header and then one line per entry, entries sorted by date, then description, then change (ascending; strings compared by their bytes). Every line is D + " | " + S + " | " + C where D is the date left-justified to 10 characters, S the description left-justified to 25 (a description longer than 25 characters becomes its first 22 characters followed by "...") and C the change right-justified to 13 characters; widths count characters, not bytes. The header uses "Date", "Description", "Change" (en_US) or "Datum", "Omschrijving", "Verandering" (nl_NL), each left-justified to its width (Change too). en_US: date MM/DD/YYYY; change is the symbol then the amount with comma thousands separators and a dot before 2 decimals, followed by one space ("$1,234.56 "), or for a negative change wrapped in parentheses with no trailing space ("($1,234.56)"). nl_NL: date DD-MM-YYYY; change is the symbol, a space, a minus sign when negative, the amount with dot thousands separators and a comma before 2 decimals, then one space ("€ -1.234,56 "). Zero is not negative
func FormatEntries(currency string, locale string, dates []string, descriptions []string, changes []int) []string {
	panic("not implemented")
}
