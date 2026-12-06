// canary: sprint-corpus-6c601083-b916-47db-9e73-b82d6993adca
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
        let a0: i64[] = [5];
        let v = solve_is_sorted(a0);
        var line: u8[>..] = [];
        line.append("@@case p000 ");
        line.append("{\"v\":");
        json::format_bool(line, v);
        line.push('}');
        line.push('\n');
        write_stdout(line);
    }
    {
        let a0: i64[] = [1, 2, 3, 4, 5];
        let v = solve_is_sorted(a0);
        var line: u8[>..] = [];
        line.append("@@case p001 ");
        line.append("{\"v\":");
        json::format_bool(line, v);
        line.push('}');
        line.push('\n');
        write_stdout(line);
    }
    {
        let a0: i64[] = [1, 3, 2, 4, 5];
        let v = solve_is_sorted(a0);
        var line: u8[>..] = [];
        line.append("@@case p002 ");
        line.append("{\"v\":");
        json::format_bool(line, v);
        line.push('}');
        line.push('\n');
        write_stdout(line);
    }
    {
        let a0: i64[] = [1, 2, 3, 4, 5, 6];
        let v = solve_is_sorted(a0);
        var line: u8[>..] = [];
        line.append("@@case p003 ");
        line.append("{\"v\":");
        json::format_bool(line, v);
        line.push('}');
        line.push('\n');
        write_stdout(line);
    }
    {
        let a0: i64[] = [1, 2, 3, 4, 5, 6, 7];
        let v = solve_is_sorted(a0);
        var line: u8[>..] = [];
        line.append("@@case p004 ");
        line.append("{\"v\":");
        json::format_bool(line, v);
        line.push('}');
        line.push('\n');
        write_stdout(line);
    }
    {
        let a0: i64[] = [1, 3, 2, 4, 5, 6, 7];
        let v = solve_is_sorted(a0);
        var line: u8[>..] = [];
        line.append("@@case p005 ");
        line.append("{\"v\":");
        json::format_bool(line, v);
        line.push('}');
        line.push('\n');
        write_stdout(line);
    }
    {
        let a0: i64[] = [];
        let v = solve_is_sorted(a0);
        var line: u8[>..] = [];
        line.append("@@case p006 ");
        line.append("{\"v\":");
        json::format_bool(line, v);
        line.push('}');
        line.push('\n');
        write_stdout(line);
    }
    {
        let a0: i64[] = [1];
        let v = solve_is_sorted(a0);
        var line: u8[>..] = [];
        line.append("@@case p007 ");
        line.append("{\"v\":");
        json::format_bool(line, v);
        line.push('}');
        line.push('\n');
        write_stdout(line);
    }
    {
        let a0: i64[] = [3, 2, 1];
        let v = solve_is_sorted(a0);
        var line: u8[>..] = [];
        line.append("@@case p008 ");
        line.append("{\"v\":");
        json::format_bool(line, v);
        line.push('}');
        line.push('\n');
        write_stdout(line);
    }
    {
        let a0: i64[] = [1, 2, 2, 2, 3, 4];
        let v = solve_is_sorted(a0);
        var line: u8[>..] = [];
        line.append("@@case p009 ");
        line.append("{\"v\":");
        json::format_bool(line, v);
        line.push('}');
        line.push('\n');
        write_stdout(line);
    }
    {
        let a0: i64[] = [1, 2, 3, 3, 3, 4];
        let v = solve_is_sorted(a0);
        var line: u8[>..] = [];
        line.append("@@case p010 ");
        line.append("{\"v\":");
        json::format_bool(line, v);
        line.push('}');
        line.push('\n');
        write_stdout(line);
    }
    {
        let a0: i64[] = [1, 2, 2, 3, 3, 4];
        let v = solve_is_sorted(a0);
        var line: u8[>..] = [];
        line.append("@@case p011 ");
        line.append("{\"v\":");
        json::format_bool(line, v);
        line.push('}');
        line.push('\n');
        write_stdout(line);
    }
    {
        let a0: i64[] = [1, 2, 3, 4];
        let v = solve_is_sorted(a0);
        var line: u8[>..] = [];
        line.append("@@case p012 ");
        line.append("{\"v\":");
        json::format_bool(line, v);
        line.push('}');
        line.push('\n');
        write_stdout(line);
    }
    {
        let a0: i64[] = [2];
        let v = solve_is_sorted(a0);
        var line: u8[>..] = [];
        line.append("@@case p013 ");
        line.append("{\"v\":");
        json::format_bool(line, v);
        line.push('}');
        line.push('\n');
        write_stdout(line);
    }
    {
        let a0: i64[] = [0, 3];
        let v = solve_is_sorted(a0);
        var line: u8[>..] = [];
        line.append("@@case p014 ");
        line.append("{\"v\":");
        json::format_bool(line, v);
        line.push('}');
        line.push('\n');
        write_stdout(line);
    }
    {
        let a0: i64[] = [1, 9];
        let v = solve_is_sorted(a0);
        var line: u8[>..] = [];
        line.append("@@case p015 ");
        line.append("{\"v\":");
        json::format_bool(line, v);
        line.push('}');
        line.push('\n');
        write_stdout(line);
    }
    {
        let a0: i64[] = [1, 8];
        let v = solve_is_sorted(a0);
        var line: u8[>..] = [];
        line.append("@@case p016 ");
        line.append("{\"v\":");
        json::format_bool(line, v);
        line.push('}');
        line.push('\n');
        write_stdout(line);
    }
    {
        let a0: i64[] = [1, 1];
        let v = solve_is_sorted(a0);
        var line: u8[>..] = [];
        line.append("@@case p017 ");
        line.append("{\"v\":");
        json::format_bool(line, v);
        line.push('}');
        line.push('\n');
        write_stdout(line);
    }
    {
        let a0: i64[] = [1, 4, 4];
        let v = solve_is_sorted(a0);
        var line: u8[>..] = [];
        line.append("@@case p018 ");
        line.append("{\"v\":");
        json::format_bool(line, v);
        line.push('}');
        line.push('\n');
        write_stdout(line);
    }
    {
        let a0: i64[] = [1, 1, 9];
        let v = solve_is_sorted(a0);
        var line: u8[>..] = [];
        line.append("@@case p019 ");
        line.append("{\"v\":");
        json::format_bool(line, v);
        line.push('}');
        line.push('\n');
        write_stdout(line);
    }
    {
        let a0: i64[] = [0, 2, 4];
        let v = solve_is_sorted(a0);
        var line: u8[>..] = [];
        line.append("@@case p020 ");
        line.append("{\"v\":");
        json::format_bool(line, v);
        line.push('}');
        line.push('\n');
        write_stdout(line);
    }
    {
        let a0: i64[] = [1, 3, 9];
        let v = solve_is_sorted(a0);
        var line: u8[>..] = [];
        line.append("@@case p021 ");
        line.append("{\"v\":");
        json::format_bool(line, v);
        line.push('}');
        line.push('\n');
        write_stdout(line);
    }
    {
        let a0: i64[] = [0, 0, 2];
        let v = solve_is_sorted(a0);
        var line: u8[>..] = [];
        line.append("@@case p022 ");
        line.append("{\"v\":");
        json::format_bool(line, v);
        line.push('}');
        line.push('\n');
        write_stdout(line);
    }
    {
        let a0: i64[] = [4, 3, 2];
        let v = solve_is_sorted(a0);
        var line: u8[>..] = [];
        line.append("@@case p023 ");
        line.append("{\"v\":");
        json::format_bool(line, v);
        line.push('}');
        line.push('\n');
        write_stdout(line);
    }
    {
        let a0: i64[] = [5, 3, 2];
        let v = solve_is_sorted(a0);
        var line: u8[>..] = [];
        line.append("@@case p024 ");
        line.append("{\"v\":");
        json::format_bool(line, v);
        line.push('}');
        line.push('\n');
        write_stdout(line);
    }
    {
        let a0: i64[] = [0, 3, 2];
        let v = solve_is_sorted(a0);
        var line: u8[>..] = [];
        line.append("@@case p025 ");
        line.append("{\"v\":");
        json::format_bool(line, v);
        line.push('}');
        line.push('\n');
        write_stdout(line);
    }
    {
        let a0: i64[] = [1, 6, 4];
        let v = solve_is_sorted(a0);
        var line: u8[>..] = [];
        line.append("@@case p026 ");
        line.append("{\"v\":");
        json::format_bool(line, v);
        line.push('}');
        line.push('\n');
        write_stdout(line);
    }
    {
        let a0: i64[] = [1, 7, 5];
        let v = solve_is_sorted(a0);
        var line: u8[>..] = [];
        line.append("@@case p027 ");
        line.append("{\"v\":");
        json::format_bool(line, v);
        line.push('}');
        line.push('\n');
        write_stdout(line);
    }
    {
        let a0: i64[] = [0, 2, 3, 4];
        let v = solve_is_sorted(a0);
        var line: u8[>..] = [];
        line.append("@@case p028 ");
        line.append("{\"v\":");
        json::format_bool(line, v);
        line.push('}');
        line.push('\n');
        write_stdout(line);
    }
    {
        let a0: i64[] = [0, 2, 4, 4];
        let v = solve_is_sorted(a0);
        var line: u8[>..] = [];
        line.append("@@case p029 ");
        line.append("{\"v\":");
        json::format_bool(line, v);
        line.push('}');
        line.push('\n');
        write_stdout(line);
    }
    {
        let a0: i64[] = [1, 1, 2, 9];
        let v = solve_is_sorted(a0);
        var line: u8[>..] = [];
        line.append("@@case p030 ");
        line.append("{\"v\":");
        json::format_bool(line, v);
        line.push('}');
        line.push('\n');
        write_stdout(line);
    }
    {
        let a0: i64[] = [0, 1, 4, 4];
        let v = solve_is_sorted(a0);
        var line: u8[>..] = [];
        line.append("@@case p031 ");
        line.append("{\"v\":");
        json::format_bool(line, v);
        line.push('}');
        line.push('\n');
        write_stdout(line);
    }
    {
        let a0: i64[] = [0, 0, 2, 2];
        let v = solve_is_sorted(a0);
        var line: u8[>..] = [];
        line.append("@@case p032 ");
        line.append("{\"v\":");
        json::format_bool(line, v);
        line.push('}');
        line.push('\n');
        write_stdout(line);
    }
    {
        let a0: i64[] = [10, 8, 9];
        let v = solve_is_sorted(a0);
        var line: u8[>..] = [];
        line.append("@@case p033 ");
        line.append("{\"v\":");
        json::format_bool(line, v);
        line.push('}');
        line.push('\n');
        write_stdout(line);
    }
    {
        let a0: i64[] = [4, 3, 2, 1];
        let v = solve_is_sorted(a0);
        var line: u8[>..] = [];
        line.append("@@case p034 ");
        line.append("{\"v\":");
        json::format_bool(line, v);
        line.push('}');
        line.push('\n');
        write_stdout(line);
    }
    {
        let a0: i64[] = [4, 1, 3, 2];
        let v = solve_is_sorted(a0);
        var line: u8[>..] = [];
        line.append("@@case p035 ");
        line.append("{\"v\":");
        json::format_bool(line, v);
        line.push('}');
        line.push('\n');
        write_stdout(line);
    }
    {
        let a0: i64[] = [1, 0, 2, 3];
        let v = solve_is_sorted(a0);
        var line: u8[>..] = [];
        line.append("@@case p036 ");
        line.append("{\"v\":");
        json::format_bool(line, v);
        line.push('}');
        line.push('\n');
        write_stdout(line);
    }
    flush_stdout();
}
