// canary: sprint-corpus-b0af0201-cda8-487c-9e91-711a306804d2

// Read one complete input row. A call after the final row returns "".
def read_input_line() -> string:
    var line = get_line("")
    // Lobster v2026.8 reads at most 999 bytes per call, excluding the newline.
    if line.length == 999:
        let chunks = [line]
        while line.length == 999:
            line = get_line("")
            chunks.push(line)
        line = concat_string(chunks, "")
    if line.length and line[line.length - 1] == 13:
        return substring(line, 0, line.length - 1)
    return line

// TODO: solve the problem and print the answer
