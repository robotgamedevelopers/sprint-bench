// canary: sprint-corpus-f7039c45-1857-4f2f-95a5-b318a3a4eced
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
        let a0: i64[] = [12, 10, 5, 6, 52, 36];
        let a1: i64 = 2;
        let v = solve_split_arr(a0, a1);
        var line: u8[>..] = [];
        line.append("@@case p000 ");
        line.append("{\"v\":");
        card_write_0(line, v);
        line.push('}');
        line.push('\n');
        write_stdout(line);
    }
    {
        let a0: i64[] = [1, 2, 3, 4];
        let a1: i64 = 1;
        let v = solve_split_arr(a0, a1);
        var line: u8[>..] = [];
        line.append("@@case p001 ");
        line.append("{\"v\":");
        card_write_0(line, v);
        line.push('}');
        line.push('\n');
        write_stdout(line);
    }
    {
        let a0: i64[] = [0, 1, 2, 3, 4, 5, 6, 7];
        let a1: i64 = 3;
        let v = solve_split_arr(a0, a1);
        var line: u8[>..] = [];
        line.append("@@case p002 ");
        line.append("{\"v\":");
        card_write_0(line, v);
        line.push('}');
        line.push('\n');
        write_stdout(line);
    }
    {
        let a0: i64[] = [];
        let a1: i64 = 0;
        let v = solve_split_arr(a0, a1);
        var line: u8[>..] = [];
        line.append("@@case p003 ");
        line.append("{\"v\":");
        card_write_0(line, v);
        line.push('}');
        line.push('\n');
        write_stdout(line);
    }
    {
        let a0: i64[] = [1, 2, 3, 1, 2, 3];
        let a1: i64 = 3;
        let v = solve_split_arr(a0, a1);
        var line: u8[>..] = [];
        line.append("@@case p004 ");
        line.append("{\"v\":");
        card_write_0(line, v);
        line.push('}');
        line.push('\n');
        write_stdout(line);
    }
    {
        let a0: i64[] = [1, 2, 3, 1, 2, 8];
        let a1: i64 = 3;
        let v = solve_split_arr(a0, a1);
        var line: u8[>..] = [];
        line.append("@@case p005 ");
        line.append("{\"v\":");
        card_write_0(line, v);
        line.push('}');
        line.push('\n');
        write_stdout(line);
    }
    {
        let a0: i64[] = [1, 2, 3, 1, 2, 3];
        let a1: i64 = 4;
        let v = solve_split_arr(a0, a1);
        var line: u8[>..] = [];
        line.append("@@case p006 ");
        line.append("{\"v\":");
        card_write_0(line, v);
        line.push('}');
        line.push('\n');
        write_stdout(line);
    }
    {
        let a0: i64[] = [1, 2, 3, 1, 2, 3];
        let a1: i64 = 5;
        let v = solve_split_arr(a0, a1);
        var line: u8[>..] = [];
        line.append("@@case p007 ");
        line.append("{\"v\":");
        card_write_0(line, v);
        line.push('}');
        line.push('\n');
        write_stdout(line);
    }
    {
        let a0: i64[] = [7, 1, 2, 3, 1, 2, 3];
        let a1: i64 = 3;
        let v = solve_split_arr(a0, a1);
        var line: u8[>..] = [];
        line.append("@@case p008 ");
        line.append("{\"v\":");
        card_write_0(line, v);
        line.push('}');
        line.push('\n');
        write_stdout(line);
    }
    {
        let a0: i64[] = [1, 2, 4, 3, 1, 2, 3];
        let a1: i64 = 4;
        let v = solve_split_arr(a0, a1);
        var line: u8[>..] = [];
        line.append("@@case p009 ");
        line.append("{\"v\":");
        card_write_0(line, v);
        line.push('}');
        line.push('\n');
        write_stdout(line);
    }
    {
        let a0: i64[] = [7, 1, 2, 3, 1, 2, 3];
        let a1: i64 = 6;
        let v = solve_split_arr(a0, a1);
        var line: u8[>..] = [];
        line.append("@@case p010 ");
        line.append("{\"v\":");
        card_write_0(line, v);
        line.push('}');
        line.push('\n');
        write_stdout(line);
    }
    {
        let a0: i64[] = [7, 1, 2, 3, 1, 2, 3, 3];
        let a1: i64 = 1;
        let v = solve_split_arr(a0, a1);
        var line: u8[>..] = [];
        line.append("@@case p011 ");
        line.append("{\"v\":");
        card_write_0(line, v);
        line.push('}');
        line.push('\n');
        write_stdout(line);
    }
    {
        let a0: i64[] = [4, 6, 10, 8, 6, 4, 2, 8];
        let a1: i64 = 4;
        let v = solve_split_arr(a0, a1);
        var line: u8[>..] = [];
        line.append("@@case p012 ");
        line.append("{\"v\":");
        card_write_0(line, v);
        line.push('}');
        line.push('\n');
        write_stdout(line);
    }
    {
        let a0: i64[] = [6, 8, 0, 8, 8, 4, 2, 0, 2];
        let a1: i64 = 0;
        let v = solve_split_arr(a0, a1);
        var line: u8[>..] = [];
        line.append("@@case p013 ");
        line.append("{\"v\":");
        card_write_0(line, v);
        line.push('}');
        line.push('\n');
        write_stdout(line);
    }
    {
        let a0: i64[] = [0, 0, 75, 4, 5, 3, 58, 8];
        let a1: i64 = 0;
        let v = solve_split_arr(a0, a1);
        var line: u8[>..] = [];
        line.append("@@case p014 ");
        line.append("{\"v\":");
        card_write_0(line, v);
        line.push('}');
        line.push('\n');
        write_stdout(line);
    }
    {
        let a0: i64[] = [4, 6, 8, 0, 8, 6, 4, 2, 0];
        let a1: i64 = 3;
        let v = solve_split_arr(a0, a1);
        var line: u8[>..] = [];
        line.append("@@case p015 ");
        line.append("{\"v\":");
        card_write_0(line, v);
        line.push('}');
        line.push('\n');
        write_stdout(line);
    }
    {
        let a0: i64[] = [6, 8, 0, 8, 6, 8, 4, 2, 0];
        let a1: i64 = 3;
        let v = solve_split_arr(a0, a1);
        var line: u8[>..] = [];
        line.append("@@case p016 ");
        line.append("{\"v\":");
        card_write_0(line, v);
        line.push('}');
        line.push('\n');
        write_stdout(line);
    }
    {
        let a0: i64[] = [2, 4, 6, 8, 10, 8, 6, 4, 2];
        let a1: i64 = 7;
        let v = solve_split_arr(a0, a1);
        var line: u8[>..] = [];
        line.append("@@case p017 ");
        line.append("{\"v\":");
        card_write_0(line, v);
        line.push('}');
        line.push('\n');
        write_stdout(line);
    }
    {
        let a0: i64[] = [4, 6, 8, 10, 8, 6, 4, 2, 8];
        let a1: i64 = 7;
        let v = solve_split_arr(a0, a1);
        var line: u8[>..] = [];
        line.append("@@case p018 ");
        line.append("{\"v\":");
        card_write_0(line, v);
        line.push('}');
        line.push('\n');
        write_stdout(line);
    }
    {
        let a0: i64[] = [4, 6, 8, 10, 8, 6, 4, 2, 8];
        let a1: i64 = 4;
        let v = solve_split_arr(a0, a1);
        var line: u8[>..] = [];
        line.append("@@case p019 ");
        line.append("{\"v\":");
        card_write_0(line, v);
        line.push('}');
        line.push('\n');
        write_stdout(line);
    }
    {
        let a0: i64[] = [2, 4, 6, 8, 10, 8, 6, 4, 2];
        let a1: i64 = 4;
        let v = solve_split_arr(a0, a1);
        var line: u8[>..] = [];
        line.append("@@case p020 ");
        line.append("{\"v\":");
        card_write_0(line, v);
        line.push('}');
        line.push('\n');
        write_stdout(line);
    }
    {
        let a0: i64[] = [4, 6, 8, 10, 8, 6, 4, 2, 8];
        let a1: i64 = 8;
        let v = solve_split_arr(a0, a1);
        var line: u8[>..] = [];
        line.append("@@case p021 ");
        line.append("{\"v\":");
        card_write_0(line, v);
        line.push('}');
        line.push('\n');
        write_stdout(line);
    }
    {
        let a0: i64[] = [2, 8, 6, 8, 10, 8, 6, 4, 2];
        let a1: i64 = 7;
        let v = solve_split_arr(a0, a1);
        var line: u8[>..] = [];
        line.append("@@case p022 ");
        line.append("{\"v\":");
        card_write_0(line, v);
        line.push('}');
        line.push('\n');
        write_stdout(line);
    }
    {
        let a0: i64[] = [7, 1, 2, 3, 1, 2, 3, 10, 3];
        let a1: i64 = 1;
        let v = solve_split_arr(a0, a1);
        var line: u8[>..] = [];
        line.append("@@case p023 ");
        line.append("{\"v\":");
        card_write_0(line, v);
        line.push('}');
        line.push('\n');
        write_stdout(line);
    }
    {
        let a0: i64[] = [7, 1, 2, 3, 1, 2, 3, 10, 3];
        let a1: i64 = 0;
        let v = solve_split_arr(a0, a1);
        var line: u8[>..] = [];
        line.append("@@case p024 ");
        line.append("{\"v\":");
        card_write_0(line, v);
        line.push('}');
        line.push('\n');
        write_stdout(line);
    }
    {
        let a0: i64[] = [2, 8, 6, 8, 10, 6, 4, 2, 6];
        let a1: i64 = 8;
        let v = solve_split_arr(a0, a1);
        var line: u8[>..] = [];
        line.append("@@case p025 ");
        line.append("{\"v\":");
        card_write_0(line, v);
        line.push('}');
        line.push('\n');
        write_stdout(line);
    }
    {
        let a0: i64[] = [2, 4, 6, 8, 0, 8, 6, 4, 2, 0];
        let a1: i64 = 3;
        let v = solve_split_arr(a0, a1);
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
