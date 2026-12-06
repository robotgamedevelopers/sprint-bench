// canary: sprint-corpus-323559cf-734f-4ee6-9dc8-38d7e5be02e9
import os;
import json;
import .solution;
fn card_write_0(out: u8[>..]&, v: const i64[]&) {
    out.push('[');
    for item, i in v {
        if i != 0 { out.push(','); }
        json::format_int(out, item);
    }
    out.push(']');
}
fn main() {
    {
        let a0: i64[] = [1, 1, 2, 2, 0, 2, 0, 2, 0, 0, 2, 7, 0, 0, 2, 7];
        let v = solve_dispatch(a0);
        var line: u8[>..] = [];
        line.append("@@case p000 ");
        line.append("{\"v\":");
        card_write_0(line, v);
        line.push('}');
        line.push('\n');
        write_stdout(line);
    }
    {
        let a0: i64[] = [1, 1, 0, 1, 0, 1, 0, 1];
        let v = solve_dispatch(a0);
        var line: u8[>..] = [];
        line.append("@@case p001 ");
        line.append("{\"v\":");
        card_write_0(line, v);
        line.push('}');
        line.push('\n');
        write_stdout(line);
    }
    {
        let a0: i64[] = [2, 2, 3, 2, 1, 2, 1, 2, 1, 2, 1, 2, 0, 0, 1, 1, 1, 0, 1, 2, 0, 1, 1, 5];
        let v = solve_dispatch(a0);
        var line: u8[>..] = [];
        line.append("@@case p002 ");
        line.append("{\"v\":");
        card_write_0(line, v);
        line.push('}');
        line.push('\n');
        write_stdout(line);
    }
    flush_stdout();
}
