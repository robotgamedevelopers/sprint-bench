// canary: sprint-corpus-a65ea070-1db9-4f03-993a-82e28f5b5dee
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
        let a0: i64[] = [];
        let v = solve_incr_list(a0);
        var line: u8[>..] = [];
        line.append("@@case p000 ");
        line.append("{\"v\":");
        card_write_0(line, v);
        line.push('}');
        line.push('\n');
        write_stdout(line);
    }
    {
        let a0: i64[] = [3, 2, 1];
        let v = solve_incr_list(a0);
        var line: u8[>..] = [];
        line.append("@@case p001 ");
        line.append("{\"v\":");
        card_write_0(line, v);
        line.push('}');
        line.push('\n');
        write_stdout(line);
    }
    {
        let a0: i64[] = [5, 2, 5, 2, 3, 3, 9, 0, 123];
        let v = solve_incr_list(a0);
        var line: u8[>..] = [];
        line.append("@@case p002 ");
        line.append("{\"v\":");
        card_write_0(line, v);
        line.push('}');
        line.push('\n');
        write_stdout(line);
    }
    {
        let a0: i64[] = [7];
        let v = solve_incr_list(a0);
        var line: u8[>..] = [];
        line.append("@@case p003 ");
        line.append("{\"v\":");
        card_write_0(line, v);
        line.push('}');
        line.push('\n');
        write_stdout(line);
    }
    {
        let a0: i64[] = [0];
        let v = solve_incr_list(a0);
        var line: u8[>..] = [];
        line.append("@@case p004 ");
        line.append("{\"v\":");
        card_write_0(line, v);
        line.push('}');
        line.push('\n');
        write_stdout(line);
    }
    {
        let a0: i64[] = [-5];
        let v = solve_incr_list(a0);
        var line: u8[>..] = [];
        line.append("@@case p005 ");
        line.append("{\"v\":");
        card_write_0(line, v);
        line.push('}');
        line.push('\n');
        write_stdout(line);
    }
    {
        let a0: i64[] = [7, 7];
        let v = solve_incr_list(a0);
        var line: u8[>..] = [];
        line.append("@@case p006 ");
        line.append("{\"v\":");
        card_write_0(line, v);
        line.push('}');
        line.push('\n');
        write_stdout(line);
    }
    {
        let a0: i64[] = [7, 6];
        let v = solve_incr_list(a0);
        var line: u8[>..] = [];
        line.append("@@case p007 ");
        line.append("{\"v\":");
        card_write_0(line, v);
        line.push('}');
        line.push('\n');
        write_stdout(line);
    }
    {
        let a0: i64[] = [8, 7];
        let v = solve_incr_list(a0);
        var line: u8[>..] = [];
        line.append("@@case p008 ");
        line.append("{\"v\":");
        card_write_0(line, v);
        line.push('}');
        line.push('\n');
        write_stdout(line);
    }
    {
        let a0: i64[] = [3, 7];
        let v = solve_incr_list(a0);
        var line: u8[>..] = [];
        line.append("@@case p009 ");
        line.append("{\"v\":");
        card_write_0(line, v);
        line.push('}');
        line.push('\n');
        write_stdout(line);
    }
    {
        let a0: i64[] = [6, 6];
        let v = solve_incr_list(a0);
        var line: u8[>..] = [];
        line.append("@@case p010 ");
        line.append("{\"v\":");
        card_write_0(line, v);
        line.push('}');
        line.push('\n');
        write_stdout(line);
    }
    {
        let a0: i64[] = [0, 6];
        let v = solve_incr_list(a0);
        var line: u8[>..] = [];
        line.append("@@case p011 ");
        line.append("{\"v\":");
        card_write_0(line, v);
        line.push('}');
        line.push('\n');
        write_stdout(line);
    }
    {
        let a0: i64[] = [-2, -1];
        let v = solve_incr_list(a0);
        var line: u8[>..] = [];
        line.append("@@case p012 ");
        line.append("{\"v\":");
        card_write_0(line, v);
        line.push('}');
        line.push('\n');
        write_stdout(line);
    }
    {
        let a0: i64[] = [7, 6, 6];
        let v = solve_incr_list(a0);
        var line: u8[>..] = [];
        line.append("@@case p013 ");
        line.append("{\"v\":");
        card_write_0(line, v);
        line.push('}');
        line.push('\n');
        write_stdout(line);
    }
    {
        let a0: i64[] = [7, 8, 7];
        let v = solve_incr_list(a0);
        var line: u8[>..] = [];
        line.append("@@case p014 ");
        line.append("{\"v\":");
        card_write_0(line, v);
        line.push('}');
        line.push('\n');
        write_stdout(line);
    }
    {
        let a0: i64[] = [9999, 7];
        let v = solve_incr_list(a0);
        var line: u8[>..] = [];
        line.append("@@case p015 ");
        line.append("{\"v\":");
        card_write_0(line, v);
        line.push('}');
        line.push('\n');
        write_stdout(line);
    }
    {
        let a0: i64[] = [0, 0, 0, 0];
        let v = solve_incr_list(a0);
        var line: u8[>..] = [];
        line.append("@@case p016 ");
        line.append("{\"v\":");
        card_write_0(line, v);
        line.push('}');
        line.push('\n');
        write_stdout(line);
    }
    {
        let a0: i64[] = [2, 2, 2, 2];
        let v = solve_incr_list(a0);
        var line: u8[>..] = [];
        line.append("@@case p017 ");
        line.append("{\"v\":");
        card_write_0(line, v);
        line.push('}');
        line.push('\n');
        write_stdout(line);
    }
    {
        let a0: i64[] = [1, 0, 0, 0];
        let v = solve_incr_list(a0);
        var line: u8[>..] = [];
        line.append("@@case p018 ");
        line.append("{\"v\":");
        card_write_0(line, v);
        line.push('}');
        line.push('\n');
        write_stdout(line);
    }
    {
        let a0: i64[] = [1, 1, 0, 0];
        let v = solve_incr_list(a0);
        var line: u8[>..] = [];
        line.append("@@case p019 ");
        line.append("{\"v\":");
        card_write_0(line, v);
        line.push('}');
        line.push('\n');
        write_stdout(line);
    }
    {
        let a0: i64[] = [7, 6, 6, 7];
        let v = solve_incr_list(a0);
        var line: u8[>..] = [];
        line.append("@@case p020 ");
        line.append("{\"v\":");
        card_write_0(line, v);
        line.push('}');
        line.push('\n');
        write_stdout(line);
    }
    {
        let a0: i64[] = [6, 6, 7, 7];
        let v = solve_incr_list(a0);
        var line: u8[>..] = [];
        line.append("@@case p021 ");
        line.append("{\"v\":");
        card_write_0(line, v);
        line.push('}');
        line.push('\n');
        write_stdout(line);
    }
    {
        let a0: i64[] = [80000, 7];
        let v = solve_incr_list(a0);
        var line: u8[>..] = [];
        line.append("@@case p022 ");
        line.append("{\"v\":");
        card_write_0(line, v);
        line.push('}');
        line.push('\n');
        write_stdout(line);
    }
    {
        let a0: i64[] = [7, 7, 7, 7];
        let v = solve_incr_list(a0);
        var line: u8[>..] = [];
        line.append("@@case p023 ");
        line.append("{\"v\":");
        card_write_0(line, v);
        line.push('}');
        line.push('\n');
        write_stdout(line);
    }
    {
        let a0: i64[] = [-10, 0, 10];
        let v = solve_incr_list(a0);
        var line: u8[>..] = [];
        line.append("@@case p024 ");
        line.append("{\"v\":");
        card_write_0(line, v);
        line.push('}');
        line.push('\n');
        write_stdout(line);
    }
    {
        let a0: i64[] = [2, -1, 500];
        let v = solve_incr_list(a0);
        var line: u8[>..] = [];
        line.append("@@case p025 ");
        line.append("{\"v\":");
        card_write_0(line, v);
        line.push('}');
        line.push('\n');
        write_stdout(line);
    }
    {
        let a0: i64[] = [-1, -5, -5];
        let v = solve_incr_list(a0);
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
