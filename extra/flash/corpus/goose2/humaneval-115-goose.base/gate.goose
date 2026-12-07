// canary: sprint-corpus-00fe01a2-3a8f-44f0-9dbd-1d12a7f0600c
import os;
import json;
import .solution;
fn card_write_0(out: u8[>..]&, v: const i64[][]&) {
    out.push('[');
    for item, i in v {
        if i != 0 { out.push(','); }
        card_write_1(out, item);
    }
    out.push(']');
}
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
        let a0: i64[][] = [[0, 0, 1, 0], [0, 1, 0, 0], [1, 1, 1, 1]];
        let a1: i64 = 1;
        let v = solve_max_fill(a0, a1);
        var line: u8[>..] = [];
        line.append("@@case p000 ");
        line.append("{\"v\":");
        json::format_int(line, v);
        line.push('}');
        line.push('\n');
        write_stdout(line);
    }
    {
        let a0: i64[][] = [[0, 0, 1, 1], [0, 0, 0, 0], [1, 1, 1, 1], [0, 1, 1, 1]];
        let a1: i64 = 2;
        let v = solve_max_fill(a0, a1);
        var line: u8[>..] = [];
        line.append("@@case p001 ");
        line.append("{\"v\":");
        json::format_int(line, v);
        line.push('}');
        line.push('\n');
        write_stdout(line);
    }
    {
        let a0: i64[][] = [[0, 0, 0], [0, 0, 0]];
        let a1: i64 = 5;
        let v = solve_max_fill(a0, a1);
        var line: u8[>..] = [];
        line.append("@@case p002 ");
        line.append("{\"v\":");
        json::format_int(line, v);
        line.push('}');
        line.push('\n');
        write_stdout(line);
    }
    {
        let a0: i64[][] = [[1, 1, 1, 1], [1, 1, 1, 1]];
        let a1: i64 = 2;
        let v = solve_max_fill(a0, a1);
        var line: u8[>..] = [];
        line.append("@@case p003 ");
        line.append("{\"v\":");
        json::format_int(line, v);
        line.push('}');
        line.push('\n');
        write_stdout(line);
    }
    {
        let a0: i64[][] = [[1, 1, 1, 1], [1, 1, 1, 1]];
        let a1: i64 = 9;
        let v = solve_max_fill(a0, a1);
        var line: u8[>..] = [];
        line.append("@@case p004 ");
        line.append("{\"v\":");
        json::format_int(line, v);
        line.push('}');
        line.push('\n');
        write_stdout(line);
    }
    {
        let a0: i64[][] = [[1]];
        let a1: i64 = 1;
        let v = solve_max_fill(a0, a1);
        var line: u8[>..] = [];
        line.append("@@case p005 ");
        line.append("{\"v\":");
        json::format_int(line, v);
        line.push('}');
        line.push('\n');
        write_stdout(line);
    }
    {
        let a0: i64[][] = [[1]];
        let a1: i64 = 5;
        let v = solve_max_fill(a0, a1);
        var line: u8[>..] = [];
        line.append("@@case p006 ");
        line.append("{\"v\":");
        json::format_int(line, v);
        line.push('}');
        line.push('\n');
        write_stdout(line);
    }
    {
        let a0: i64[][] = [[0]];
        let a1: i64 = 1;
        let v = solve_max_fill(a0, a1);
        var line: u8[>..] = [];
        line.append("@@case p007 ");
        line.append("{\"v\":");
        json::format_int(line, v);
        line.push('}');
        line.push('\n');
        write_stdout(line);
    }
    {
        let a0: i64[][] = [[1]];
        let a1: i64 = 10;
        let v = solve_max_fill(a0, a1);
        var line: u8[>..] = [];
        line.append("@@case p008 ");
        line.append("{\"v\":");
        json::format_int(line, v);
        line.push('}');
        line.push('\n');
        write_stdout(line);
    }
    {
        let a0: i64[][] = [[1, 0]];
        let a1: i64 = 6;
        let v = solve_max_fill(a0, a1);
        var line: u8[>..] = [];
        line.append("@@case p009 ");
        line.append("{\"v\":");
        json::format_int(line, v);
        line.push('}');
        line.push('\n');
        write_stdout(line);
    }
    {
        let a0: i64[][] = [[1, 1, 1]];
        let a1: i64 = 2;
        let v = solve_max_fill(a0, a1);
        var line: u8[>..] = [];
        line.append("@@case p010 ");
        line.append("{\"v\":");
        json::format_int(line, v);
        line.push('}');
        line.push('\n');
        write_stdout(line);
    }
    {
        let a0: i64[][] = [[0, 0, 0]];
        let a1: i64 = 2;
        let v = solve_max_fill(a0, a1);
        var line: u8[>..] = [];
        line.append("@@case p011 ");
        line.append("{\"v\":");
        json::format_int(line, v);
        line.push('}');
        line.push('\n');
        write_stdout(line);
    }
    {
        let a0: i64[][] = [[1, 1, 1]];
        let a1: i64 = 4;
        let v = solve_max_fill(a0, a1);
        var line: u8[>..] = [];
        line.append("@@case p012 ");
        line.append("{\"v\":");
        json::format_int(line, v);
        line.push('}');
        line.push('\n');
        write_stdout(line);
    }
    {
        let a0: i64[][] = [[0, 0, 0]];
        let a1: i64 = 7;
        let v = solve_max_fill(a0, a1);
        var line: u8[>..] = [];
        line.append("@@case p013 ");
        line.append("{\"v\":");
        json::format_int(line, v);
        line.push('}');
        line.push('\n');
        write_stdout(line);
    }
    {
        let a0: i64[][] = [[0, 0, 0]];
        let a1: i64 = 3;
        let v = solve_max_fill(a0, a1);
        var line: u8[>..] = [];
        line.append("@@case p014 ");
        line.append("{\"v\":");
        json::format_int(line, v);
        line.push('}');
        line.push('\n');
        write_stdout(line);
    }
    {
        let a0: i64[][] = [[0, 0, 0]];
        let a1: i64 = 6;
        let v = solve_max_fill(a0, a1);
        var line: u8[>..] = [];
        line.append("@@case p015 ");
        line.append("{\"v\":");
        json::format_int(line, v);
        line.push('}');
        line.push('\n');
        write_stdout(line);
    }
    {
        let a0: i64[][] = [[1, 1, 1]];
        let a1: i64 = 7;
        let v = solve_max_fill(a0, a1);
        var line: u8[>..] = [];
        line.append("@@case p016 ");
        line.append("{\"v\":");
        json::format_int(line, v);
        line.push('}');
        line.push('\n');
        write_stdout(line);
    }
    {
        let a0: i64[][] = [[1, 1, 1]];
        let a1: i64 = 1;
        let v = solve_max_fill(a0, a1);
        var line: u8[>..] = [];
        line.append("@@case p017 ");
        line.append("{\"v\":");
        json::format_int(line, v);
        line.push('}');
        line.push('\n');
        write_stdout(line);
    }
    {
        let a0: i64[][] = [[1, 1, 1]];
        let a1: i64 = 6;
        let v = solve_max_fill(a0, a1);
        var line: u8[>..] = [];
        line.append("@@case p018 ");
        line.append("{\"v\":");
        json::format_int(line, v);
        line.push('}');
        line.push('\n');
        write_stdout(line);
    }
    {
        let a0: i64[][] = [[1, 1, 0]];
        let a1: i64 = 2;
        let v = solve_max_fill(a0, a1);
        var line: u8[>..] = [];
        line.append("@@case p019 ");
        line.append("{\"v\":");
        json::format_int(line, v);
        line.push('}');
        line.push('\n');
        write_stdout(line);
    }
    {
        let a0: i64[][] = [[0, 0, 0, 0]];
        let a1: i64 = 1;
        let v = solve_max_fill(a0, a1);
        var line: u8[>..] = [];
        line.append("@@case p020 ");
        line.append("{\"v\":");
        json::format_int(line, v);
        line.push('}');
        line.push('\n');
        write_stdout(line);
    }
    {
        let a0: i64[][] = [[0, 0, 0, 0]];
        let a1: i64 = 3;
        let v = solve_max_fill(a0, a1);
        var line: u8[>..] = [];
        line.append("@@case p021 ");
        line.append("{\"v\":");
        json::format_int(line, v);
        line.push('}');
        line.push('\n');
        write_stdout(line);
    }
    {
        let a0: i64[][] = [[0, 0, 0, 0]];
        let a1: i64 = 4;
        let v = solve_max_fill(a0, a1);
        var line: u8[>..] = [];
        line.append("@@case p022 ");
        line.append("{\"v\":");
        json::format_int(line, v);
        line.push('}');
        line.push('\n');
        write_stdout(line);
    }
    {
        let a0: i64[][] = [[0, 0, 0, 0]];
        let a1: i64 = 5;
        let v = solve_max_fill(a0, a1);
        var line: u8[>..] = [];
        line.append("@@case p023 ");
        line.append("{\"v\":");
        json::format_int(line, v);
        line.push('}');
        line.push('\n');
        write_stdout(line);
    }
    {
        let a0: i64[][] = [[1, 1, 1, 1]];
        let a1: i64 = 7;
        let v = solve_max_fill(a0, a1);
        var line: u8[>..] = [];
        line.append("@@case p024 ");
        line.append("{\"v\":");
        json::format_int(line, v);
        line.push('}');
        line.push('\n');
        write_stdout(line);
    }
    {
        let a0: i64[][] = [[1, 0, 0, 0]];
        let a1: i64 = 1;
        let v = solve_max_fill(a0, a1);
        var line: u8[>..] = [];
        line.append("@@case p025 ");
        line.append("{\"v\":");
        json::format_int(line, v);
        line.push('}');
        line.push('\n');
        write_stdout(line);
    }
    {
        let a0: i64[][] = [[0, 0, 0, 0]];
        let a1: i64 = 6;
        let v = solve_max_fill(a0, a1);
        var line: u8[>..] = [];
        line.append("@@case p026 ");
        line.append("{\"v\":");
        json::format_int(line, v);
        line.push('}');
        line.push('\n');
        write_stdout(line);
    }
    {
        let a0: i64[][] = [[1, 1, 1, 1]];
        let a1: i64 = 6;
        let v = solve_max_fill(a0, a1);
        var line: u8[>..] = [];
        line.append("@@case p027 ");
        line.append("{\"v\":");
        json::format_int(line, v);
        line.push('}');
        line.push('\n');
        write_stdout(line);
    }
    {
        let a0: i64[][] = [[0, 0, 0, 1]];
        let a1: i64 = 1;
        let v = solve_max_fill(a0, a1);
        var line: u8[>..] = [];
        line.append("@@case p028 ");
        line.append("{\"v\":");
        json::format_int(line, v);
        line.push('}');
        line.push('\n');
        write_stdout(line);
    }
    flush_stdout();
}
