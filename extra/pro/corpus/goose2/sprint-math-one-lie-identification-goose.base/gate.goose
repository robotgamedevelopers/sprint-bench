// canary: sprint-corpus-1ea9959e-851e-4d0a-956b-059a972963e3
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
        let a0: i64 = 2;
        let a1: i64 = 3;
        let a2: i64[] = [2];
        let a3: i64[] = [1];
        let v = solve_certify_identification(a0, a1, a2, a3);
        var line: u8[>..] = [];
        line.append("@@case p-majority ");
        line.append("{\"v\":");
        card_write_1(line, v);
        line.push('}');
        line.push('\n');
        write_stdout(line);
    }
    {
        let a0: i64 = 2;
        let a1: i64 = 2;
        let a2: i64[] = [2];
        let a3: i64[] = [1];
        let v = solve_certify_identification(a0, a1, a2, a3);
        var line: u8[>..] = [];
        line.append("@@case p-two-reports ");
        line.append("{\"v\":");
        card_write_1(line, v);
        line.push('}');
        line.push('\n');
        write_stdout(line);
    }
    {
        let a0: i64 = 3;
        let a1: i64 = 0;
        let a2: i64[] = [2, 4];
        let a3: i64[] = [0, 3];
        let v = solve_certify_identification(a0, a1, a2, a3);
        var line: u8[>..] = [];
        line.append("@@case p-disabled ");
        line.append("{\"v\":");
        card_write_1(line, v);
        line.push('}');
        line.push('\n');
        write_stdout(line);
    }
    flush_stdout();
}
