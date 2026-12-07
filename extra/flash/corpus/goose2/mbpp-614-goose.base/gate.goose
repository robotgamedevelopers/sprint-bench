// canary: sprint-corpus-16efb5d2-0fab-49d6-9cce-07aa053d745a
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
        let a0: i64[][] = [[1, 3], [5, 6, 7], [2, 6]];
        let v = solve_cummulative_sum(a0);
        var line: u8[>..] = [];
        line.append("@@case p000 ");
        line.append("{\"v\":");
        json::format_int(line, v);
        line.push('}');
        line.push('\n');
        write_stdout(line);
    }
    {
        let a0: i64[][] = [[2, 4], [6, 7, 8], [3, 7]];
        let v = solve_cummulative_sum(a0);
        var line: u8[>..] = [];
        line.append("@@case p001 ");
        line.append("{\"v\":");
        json::format_int(line, v);
        line.push('}');
        line.push('\n');
        write_stdout(line);
    }
    {
        let a0: i64[][] = [[3, 5], [7, 8, 9], [4, 8]];
        let v = solve_cummulative_sum(a0);
        var line: u8[>..] = [];
        line.append("@@case p002 ");
        line.append("{\"v\":");
        json::format_int(line, v);
        line.push('}');
        line.push('\n');
        write_stdout(line);
    }
    {
        let a0: i64[][] = [];
        let v = solve_cummulative_sum(a0);
        var line: u8[>..] = [];
        line.append("@@case p003 ");
        line.append("{\"v\":");
        json::format_int(line, v);
        line.push('}');
        line.push('\n');
        write_stdout(line);
    }
    {
        let a0: i64[][] = [[10, -5]];
        let v = solve_cummulative_sum(a0);
        var line: u8[>..] = [];
        line.append("@@case p004 ");
        line.append("{\"v\":");
        json::format_int(line, v);
        line.push('}');
        line.push('\n');
        write_stdout(line);
    }
    {
        let a0: i64[][] = [[1, 2, 3]];
        let v = solve_cummulative_sum(a0);
        var line: u8[>..] = [];
        line.append("@@case p005 ");
        line.append("{\"v\":");
        json::format_int(line, v);
        line.push('}');
        line.push('\n');
        write_stdout(line);
    }
    {
        let a0: i64[][] = [[180, -2]];
        let v = solve_cummulative_sum(a0);
        var line: u8[>..] = [];
        line.append("@@case p006 ");
        line.append("{\"v\":");
        json::format_int(line, v);
        line.push('}');
        line.push('\n');
        write_stdout(line);
    }
    {
        let a0: i64[][] = [[180, 7, -2]];
        let v = solve_cummulative_sum(a0);
        var line: u8[>..] = [];
        line.append("@@case p007 ");
        line.append("{\"v\":");
        json::format_int(line, v);
        line.push('}');
        line.push('\n');
        write_stdout(line);
    }
    {
        let a0: i64[][] = [[3, 5, -2, -4, 6]];
        let v = solve_cummulative_sum(a0);
        var line: u8[>..] = [];
        line.append("@@case p008 ");
        line.append("{\"v\":");
        json::format_int(line, v);
        line.push('}');
        line.push('\n');
        write_stdout(line);
    }
    {
        let a0: i64[][] = [[10, -5], [7, -2]];
        let v = solve_cummulative_sum(a0);
        var line: u8[>..] = [];
        line.append("@@case p009 ");
        line.append("{\"v\":");
        json::format_int(line, v);
        line.push('}');
        line.push('\n');
        write_stdout(line);
    }
    {
        let a0: i64[][] = [[3, 5, -2, -4, 6, -4]];
        let v = solve_cummulative_sum(a0);
        var line: u8[>..] = [];
        line.append("@@case p010 ");
        line.append("{\"v\":");
        json::format_int(line, v);
        line.push('}');
        line.push('\n');
        write_stdout(line);
    }
    {
        let a0: i64[][] = [[10, -4], [7, -2, 7]];
        let v = solve_cummulative_sum(a0);
        var line: u8[>..] = [];
        line.append("@@case p011 ");
        line.append("{\"v\":");
        json::format_int(line, v);
        line.push('}');
        line.push('\n');
        write_stdout(line);
    }
    {
        let a0: i64[][] = [[7, 9, 9], [1, 2, 3, 1]];
        let v = solve_cummulative_sum(a0);
        var line: u8[>..] = [];
        line.append("@@case p012 ");
        line.append("{\"v\":");
        json::format_int(line, v);
        line.push('}');
        line.push('\n');
        write_stdout(line);
    }
    {
        let a0: i64[][] = [[4, 5, 6], [7, 8, 9, 9]];
        let v = solve_cummulative_sum(a0);
        var line: u8[>..] = [];
        line.append("@@case p013 ");
        line.append("{\"v\":");
        json::format_int(line, v);
        line.push('}');
        line.push('\n');
        write_stdout(line);
    }
    {
        let a0: i64[][] = [[180, -2], [180, -2]];
        let v = solve_cummulative_sum(a0);
        var line: u8[>..] = [];
        line.append("@@case p014 ");
        line.append("{\"v\":");
        json::format_int(line, v);
        line.push('}');
        line.push('\n');
        write_stdout(line);
    }
    {
        let a0: i64[][] = [[0, 0, 0, 0], [0, 0, 0, 0, 0]];
        let v = solve_cummulative_sum(a0);
        var line: u8[>..] = [];
        line.append("@@case p015 ");
        line.append("{\"v\":");
        json::format_int(line, v);
        line.push('}');
        line.push('\n');
        write_stdout(line);
    }
    {
        let a0: i64[][] = [[7, 9, 9, 9, 9], [7, 8, 9, 9]];
        let v = solve_cummulative_sum(a0);
        var line: u8[>..] = [];
        line.append("@@case p016 ");
        line.append("{\"v\":");
        json::format_int(line, v);
        line.push('}');
        line.push('\n');
        write_stdout(line);
    }
    {
        let a0: i64[][] = [[10, -5], [7, -2], [7, -2]];
        let v = solve_cummulative_sum(a0);
        var line: u8[>..] = [];
        line.append("@@case p017 ");
        line.append("{\"v\":");
        json::format_int(line, v);
        line.push('}');
        line.push('\n');
        write_stdout(line);
    }
    {
        let a0: i64[][] = [[10, -4], [10], [7, -2, 7]];
        let v = solve_cummulative_sum(a0);
        var line: u8[>..] = [];
        line.append("@@case p018 ");
        line.append("{\"v\":");
        json::format_int(line, v);
        line.push('}');
        line.push('\n');
        write_stdout(line);
    }
    {
        let a0: i64[][] = [[1, 2, 3, 4, 5, 6, 7, 8, 9, 10]];
        let v = solve_cummulative_sum(a0);
        var line: u8[>..] = [];
        line.append("@@case p019 ");
        line.append("{\"v\":");
        json::format_int(line, v);
        line.push('}');
        line.push('\n');
        write_stdout(line);
    }
    {
        let a0: i64[][] = [[3, 5, -2, -4, 6], [-1, 2, -3]];
        let v = solve_cummulative_sum(a0);
        var line: u8[>..] = [];
        line.append("@@case p020 ");
        line.append("{\"v\":");
        json::format_int(line, v);
        line.push('}');
        line.push('\n');
        write_stdout(line);
    }
    {
        let a0: i64[][] = [[1, 2, 3, 3, 5, 6, 7, 8, 9, 10]];
        let v = solve_cummulative_sum(a0);
        var line: u8[>..] = [];
        line.append("@@case p021 ");
        line.append("{\"v\":");
        json::format_int(line, v);
        line.push('}');
        line.push('\n');
        write_stdout(line);
    }
    {
        let a0: i64[][] = [[10, -5], [-3, -8, 2], [7, -2]];
        let v = solve_cummulative_sum(a0);
        var line: u8[>..] = [];
        line.append("@@case p022 ");
        line.append("{\"v\":");
        json::format_int(line, v);
        line.push('}');
        line.push('\n');
        write_stdout(line);
    }
    {
        let a0: i64[][] = [[1, 2, 3], [4, 5, 6], [7, 8, 9]];
        let v = solve_cummulative_sum(a0);
        var line: u8[>..] = [];
        line.append("@@case p023 ");
        line.append("{\"v\":");
        json::format_int(line, v);
        line.push('}');
        line.push('\n');
        write_stdout(line);
    }
    {
        let a0: i64[][] = [[-1, 7, 8, -2], [-1, 7, 8, -2]];
        let v = solve_cummulative_sum(a0);
        var line: u8[>..] = [];
        line.append("@@case p024 ");
        line.append("{\"v\":");
        json::format_int(line, v);
        line.push('}');
        line.push('\n');
        write_stdout(line);
    }
    {
        let a0: i64[][] = [[10, -5], [7, 140], [10, -5]];
        let v = solve_cummulative_sum(a0);
        var line: u8[>..] = [];
        line.append("@@case p025 ");
        line.append("{\"v\":");
        json::format_int(line, v);
        line.push('}');
        line.push('\n');
        write_stdout(line);
    }
    {
        let a0: i64[][] = [[10, -4], [], [7, -2, 7], [10]];
        let v = solve_cummulative_sum(a0);
        var line: u8[>..] = [];
        line.append("@@case p026 ");
        line.append("{\"v\":");
        json::format_int(line, v);
        line.push('}');
        line.push('\n');
        write_stdout(line);
    }
    flush_stdout();
}
