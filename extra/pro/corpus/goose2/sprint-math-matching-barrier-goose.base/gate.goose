// canary: sprint-corpus-7ad3a952-51f2-41e3-9388-b4a38abf36e6
import os;
import json;
import .solution;
fn card_write_1(out: u8[>..]&, v: const i64[]&) {
    out.push('[');
    for item, i in v {
        if i != 0 { out.push(','); }
        json::format_int(out, item);
    }
    out.push(']');
}
fn main() {
    {
        let a0: i64 = 4;
        let a1: i64[] = [0, 1, 1, 2, 2, 3];
        let v = solve_certify_matching(a0, a1);
        var line: u8[>..] = [];
        line.append("@@case p000 ");
        line.append("{\"v\":");
        card_write_1(line, v);
        line.push('}');
        line.push('\n');
        write_stdout(line);
    }
    {
        let a0: i64 = 4;
        let a1: i64[] = [0, 1, 0, 2, 0, 3];
        let v = solve_certify_matching(a0, a1);
        var line: u8[>..] = [];
        line.append("@@case p001 ");
        line.append("{\"v\":");
        card_write_1(line, v);
        line.push('}');
        line.push('\n');
        write_stdout(line);
    }
    {
        let a0: i64 = 6;
        let a1: i64[] = [0, 1, 1, 2, 0, 2, 0, 3, 0, 4, 0, 5];
        let v = solve_certify_matching(a0, a1);
        var line: u8[>..] = [];
        line.append("@@case p002 ");
        line.append("{\"v\":");
        card_write_1(line, v);
        line.push('}');
        line.push('\n');
        write_stdout(line);
    }
    {
        let a0: i64 = 1;
        let a1: i64[] = [];
        let v = solve_certify_matching(a0, a1);
        var line: u8[>..] = [];
        line.append("@@case p003 ");
        line.append("{\"v\":");
        card_write_1(line, v);
        line.push('}');
        line.push('\n');
        write_stdout(line);
    }
    flush_stdout();
}
