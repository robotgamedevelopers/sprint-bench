// canary: sprint-corpus-0389f7b6-c336-4ee2-96f9-24ca29e056bd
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
        let a0: i64[] = [1, 2, 3, 4, 5, 6];
        let a1: i64 = 4;
        let v = solve_reverse_array_upto_k(a0, a1);
        var line: u8[>..] = [];
        line.append("@@case p000 ");
        line.append("{\"v\":");
        card_write_0(line, v);
        line.push('}');
        line.push('\n');
        write_stdout(line);
    }
    {
        let a0: i64[] = [4, 5, 6, 7];
        let a1: i64 = 2;
        let v = solve_reverse_array_upto_k(a0, a1);
        var line: u8[>..] = [];
        line.append("@@case p001 ");
        line.append("{\"v\":");
        card_write_0(line, v);
        line.push('}');
        line.push('\n');
        write_stdout(line);
    }
    {
        let a0: i64[] = [9, 8, 7, 6, 5];
        let a1: i64 = 3;
        let v = solve_reverse_array_upto_k(a0, a1);
        var line: u8[>..] = [];
        line.append("@@case p002 ");
        line.append("{\"v\":");
        card_write_0(line, v);
        line.push('}');
        line.push('\n');
        write_stdout(line);
    }
    {
        let a0: i64[] = [6, 5, 3, 2];
        let a1: i64 = 4;
        let v = solve_reverse_array_upto_k(a0, a1);
        var line: u8[>..] = [];
        line.append("@@case p003 ");
        line.append("{\"v\":");
        card_write_0(line, v);
        line.push('}');
        line.push('\n');
        write_stdout(line);
    }
    {
        let a0: i64[] = [9, 2, 5, 3];
        let a1: i64 = 3;
        let v = solve_reverse_array_upto_k(a0, a1);
        var line: u8[>..] = [];
        line.append("@@case p004 ");
        line.append("{\"v\":");
        card_write_0(line, v);
        line.push('}');
        line.push('\n');
        write_stdout(line);
    }
    {
        let a0: i64[] = [9, 2, 1, 5, 3];
        let a1: i64 = 4;
        let v = solve_reverse_array_upto_k(a0, a1);
        var line: u8[>..] = [];
        line.append("@@case p005 ");
        line.append("{\"v\":");
        card_write_0(line, v);
        line.push('}');
        line.push('\n');
        write_stdout(line);
    }
    {
        let a0: i64[] = [6, 9, 2, 5, 3];
        let a1: i64 = 5;
        let v = solve_reverse_array_upto_k(a0, a1);
        var line: u8[>..] = [];
        line.append("@@case p006 ");
        line.append("{\"v\":");
        card_write_0(line, v);
        line.push('}');
        line.push('\n');
        write_stdout(line);
    }
    {
        let a0: i64[] = [9, 2, 1, 5, 3];
        let a1: i64 = 1;
        let v = solve_reverse_array_upto_k(a0, a1);
        var line: u8[>..] = [];
        line.append("@@case p007 ");
        line.append("{\"v\":");
        card_write_0(line, v);
        line.push('}');
        line.push('\n');
        write_stdout(line);
    }
    {
        let a0: i64[] = [6, 2, 1, 5, 3];
        let a1: i64 = 4;
        let v = solve_reverse_array_upto_k(a0, a1);
        var line: u8[>..] = [];
        line.append("@@case p008 ");
        line.append("{\"v\":");
        card_write_0(line, v);
        line.push('}');
        line.push('\n');
        write_stdout(line);
    }
    {
        let a0: i64[] = [6, 9, 2, 5, 3];
        let a1: i64 = 2;
        let v = solve_reverse_array_upto_k(a0, a1);
        var line: u8[>..] = [];
        line.append("@@case p009 ");
        line.append("{\"v\":");
        card_write_0(line, v);
        line.push('}');
        line.push('\n');
        write_stdout(line);
    }
    {
        let a0: i64[] = [5, 2, 1, 5, 3];
        let a1: i64 = 5;
        let v = solve_reverse_array_upto_k(a0, a1);
        var line: u8[>..] = [];
        line.append("@@case p010 ");
        line.append("{\"v\":");
        card_write_0(line, v);
        line.push('}');
        line.push('\n');
        write_stdout(line);
    }
    {
        let a0: i64[] = [9, 2, 1, 5, 3];
        let a1: i64 = 3;
        let v = solve_reverse_array_upto_k(a0, a1);
        var line: u8[>..] = [];
        line.append("@@case p011 ");
        line.append("{\"v\":");
        card_write_0(line, v);
        line.push('}');
        line.push('\n');
        write_stdout(line);
    }
    {
        let a0: i64[] = [6, 2, 5, 3, 2];
        let a1: i64 = 4;
        let v = solve_reverse_array_upto_k(a0, a1);
        var line: u8[>..] = [];
        line.append("@@case p012 ");
        line.append("{\"v\":");
        card_write_0(line, v);
        line.push('}');
        line.push('\n');
        write_stdout(line);
    }
    {
        let a0: i64[] = [6, 9, 2, 5, 3];
        let a1: i64 = 1;
        let v = solve_reverse_array_upto_k(a0, a1);
        var line: u8[>..] = [];
        line.append("@@case p013 ");
        line.append("{\"v\":");
        card_write_0(line, v);
        line.push('}');
        line.push('\n');
        write_stdout(line);
    }
    {
        let a0: i64[] = [6, 1, 6, 5, 3];
        let a1: i64 = 4;
        let v = solve_reverse_array_upto_k(a0, a1);
        var line: u8[>..] = [];
        line.append("@@case p014 ");
        line.append("{\"v\":");
        card_write_0(line, v);
        line.push('}');
        line.push('\n');
        write_stdout(line);
    }
    {
        let a0: i64[] = [9, 2, 1, 5, 3];
        let a1: i64 = 2;
        let v = solve_reverse_array_upto_k(a0, a1);
        var line: u8[>..] = [];
        line.append("@@case p015 ");
        line.append("{\"v\":");
        card_write_0(line, v);
        line.push('}');
        line.push('\n');
        write_stdout(line);
    }
    {
        let a0: i64[] = [6, 9, 2, 1, 5, 3];
        let a1: i64 = 4;
        let v = solve_reverse_array_upto_k(a0, a1);
        var line: u8[>..] = [];
        line.append("@@case p016 ");
        line.append("{\"v\":");
        card_write_0(line, v);
        line.push('}');
        line.push('\n');
        write_stdout(line);
    }
    {
        let a0: i64[] = [6, 9, 2, 1, 5, 3];
        let a1: i64 = 5;
        let v = solve_reverse_array_upto_k(a0, a1);
        var line: u8[>..] = [];
        line.append("@@case p017 ");
        line.append("{\"v\":");
        card_write_0(line, v);
        line.push('}');
        line.push('\n');
        write_stdout(line);
    }
    {
        let a0: i64[] = [9, 2, 9, 1, 5, 3];
        let a1: i64 = 4;
        let v = solve_reverse_array_upto_k(a0, a1);
        var line: u8[>..] = [];
        line.append("@@case p018 ");
        line.append("{\"v\":");
        card_write_0(line, v);
        line.push('}');
        line.push('\n');
        write_stdout(line);
    }
    {
        let a0: i64[] = [9, 2, 9, 1, 5, 3];
        let a1: i64 = 1;
        let v = solve_reverse_array_upto_k(a0, a1);
        var line: u8[>..] = [];
        line.append("@@case p019 ");
        line.append("{\"v\":");
        card_write_0(line, v);
        line.push('}');
        line.push('\n');
        write_stdout(line);
    }
    {
        let a0: i64[] = [6, 9, 2, 1, 5, 3];
        let a1: i64 = 3;
        let v = solve_reverse_array_upto_k(a0, a1);
        var line: u8[>..] = [];
        line.append("@@case p020 ");
        line.append("{\"v\":");
        card_write_0(line, v);
        line.push('}');
        line.push('\n');
        write_stdout(line);
    }
    {
        let a0: i64[] = [6, 9, 2, 1, 5, 3];
        let a1: i64 = 2;
        let v = solve_reverse_array_upto_k(a0, a1);
        var line: u8[>..] = [];
        line.append("@@case p021 ");
        line.append("{\"v\":");
        card_write_0(line, v);
        line.push('}');
        line.push('\n');
        write_stdout(line);
    }
    {
        let a0: i64[] = [6, 9, 2, 1, 5, 3];
        let a1: i64 = 1;
        let v = solve_reverse_array_upto_k(a0, a1);
        var line: u8[>..] = [];
        line.append("@@case p022 ");
        line.append("{\"v\":");
        card_write_0(line, v);
        line.push('}');
        line.push('\n');
        write_stdout(line);
    }
    {
        let a0: i64[] = [9, 2, 1, 5, 3, 2];
        let a1: i64 = 1;
        let v = solve_reverse_array_upto_k(a0, a1);
        var line: u8[>..] = [];
        line.append("@@case p023 ");
        line.append("{\"v\":");
        card_write_0(line, v);
        line.push('}');
        line.push('\n');
        write_stdout(line);
    }
    {
        let a0: i64[] = [6, 2, 1, 6, 5, 3];
        let a1: i64 = 4;
        let v = solve_reverse_array_upto_k(a0, a1);
        var line: u8[>..] = [];
        line.append("@@case p024 ");
        line.append("{\"v\":");
        card_write_0(line, v);
        line.push('}');
        line.push('\n');
        write_stdout(line);
    }
    {
        let a0: i64[] = [5, 2, 1, 6, 5, 3];
        let a1: i64 = 5;
        let v = solve_reverse_array_upto_k(a0, a1);
        var line: u8[>..] = [];
        line.append("@@case p025 ");
        line.append("{\"v\":");
        card_write_0(line, v);
        line.push('}');
        line.push('\n');
        write_stdout(line);
    }
    {
        let a0: i64[] = [9, 2, 9, 1, 5, 3];
        let a1: i64 = 3;
        let v = solve_reverse_array_upto_k(a0, a1);
        var line: u8[>..] = [];
        line.append("@@case p026 ");
        line.append("{\"v\":");
        card_write_0(line, v);
        line.push('}');
        line.push('\n');
        write_stdout(line);
    }
    flush_stdout();
}
