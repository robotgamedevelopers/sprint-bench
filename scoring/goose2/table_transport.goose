// The bridge writes one space-delimited ASCII request. Keep words as byte
// slices so int64 decimal strings and text/bytes hex prefixes arrive intact.
import os;

fn table_read_tokens(line: u8[>..]&, tokens: u8[:][>..]&) {
    if !read_line(line) { exit(1); }
    var start: i64 = 0;
    for i in line.len {
        let c = line[i];
        if c == ' ' {
            if i == start { exit(1); }
            tokens.push(line[start..i]);
            start = i + 1;
        } else if c < 33 || c > 126 {
            exit(1);
        }
    }
    if start == line.len { exit(1); }
    tokens.push(line[start..]);
}

// The solver's run was called: a failure it reports (ok false) or a reply that is not one
// nonempty printable ASCII line is a completed observation, one reply the scorer reads as a
// named mismatch (tools/compare_cases.py SOLVER_FAULTS), never a missing reply.
fn table_send_reply(ok: bool, reply: u8[:]) {
    if !ok {
        write_stdout("refuse solver_exception\n");
        flush_stdout();
        exit(0);
    }
    var printable = reply.len != 0;
    for c in reply {
        if c < 32 || c > 126 { printable = false; }
    }
    if !printable {
        write_stdout("refuse solver_wrong_shape\n");
        flush_stdout();
        exit(0);
    }
    write_stdout(reply);
    write_stdout("\n");
    flush_stdout();
}
