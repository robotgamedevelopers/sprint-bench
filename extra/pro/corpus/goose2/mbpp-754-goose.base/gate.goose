// canary: sprint-corpus-8d7b5983-a584-45aa-935d-d12ddf12f151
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
        let a0: i64[] = [1, 1, 3, 4, 5, 6, 7];
        let a1: i64[] = [0, 1, 2, 3, 4, 5, 7];
        let a2: i64[] = [0, 1, 2, 3, 4, 5, 7];
        let v = solve_extract_index_list(a0, a1, a2);
        var line: u8[>..] = [];
        line.append("@@case p000 ");
        line.append("{\"v\":");
        card_write_0(line, v);
        line.push('}');
        line.push('\n');
        write_stdout(line);
    }
    {
        let a0: i64[] = [1, 1, 3, 4, 5, 6, 7];
        let a1: i64[] = [0, 1, 2, 3, 4, 6, 5];
        let a2: i64[] = [0, 1, 2, 3, 4, 6, 7];
        let v = solve_extract_index_list(a0, a1, a2);
        var line: u8[>..] = [];
        line.append("@@case p001 ");
        line.append("{\"v\":");
        card_write_0(line, v);
        line.push('}');
        line.push('\n');
        write_stdout(line);
    }
    {
        let a0: i64[] = [1, 1, 3, 4, 6, 5, 6];
        let a1: i64[] = [0, 1, 2, 3, 4, 5, 7];
        let a2: i64[] = [0, 1, 2, 3, 4, 5, 7];
        let v = solve_extract_index_list(a0, a1, a2);
        var line: u8[>..] = [];
        line.append("@@case p002 ");
        line.append("{\"v\":");
        card_write_0(line, v);
        line.push('}');
        line.push('\n');
        write_stdout(line);
    }
    {
        let a0: i64[] = [1, 2, 3, 4, 6, 6, 6];
        let a1: i64[] = [0, 1, 2, 3, 4, 5, 7];
        let a2: i64[] = [0, 1, 2, 3, 4, 5, 7];
        let v = solve_extract_index_list(a0, a1, a2);
        var line: u8[>..] = [];
        line.append("@@case p003 ");
        line.append("{\"v\":");
        card_write_0(line, v);
        line.push('}');
        line.push('\n');
        write_stdout(line);
    }
    {
        let a0: i64[] = [];
        let a1: i64[] = [];
        let a2: i64[] = [];
        let v = solve_extract_index_list(a0, a1, a2);
        var line: u8[>..] = [];
        line.append("@@case p004 ");
        line.append("{\"v\":");
        card_write_0(line, v);
        line.push('}');
        line.push('\n');
        write_stdout(line);
    }
    {
        let a0: i64[] = [10, 30];
        let a1: i64[] = [0, 10];
        let a2: i64[] = [0, 10];
        let v = solve_extract_index_list(a0, a1, a2);
        var line: u8[>..] = [];
        line.append("@@case p005 ");
        line.append("{\"v\":");
        card_write_0(line, v);
        line.push('}');
        line.push('\n');
        write_stdout(line);
    }
    {
        let a0: i64[] = [1, 2, 3];
        let a1: i64[] = [3, 2, 3];
        let a2: i64[] = [3, 2, 3];
        let v = solve_extract_index_list(a0, a1, a2);
        var line: u8[>..] = [];
        line.append("@@case p006 ");
        line.append("{\"v\":");
        card_write_0(line, v);
        line.push('}');
        line.push('\n');
        write_stdout(line);
    }
    {
        let a0: i64[] = [1, 2, 3];
        let a1: i64[] = [1, 3, 3];
        let a2: i64[] = [1, 2, 3];
        let v = solve_extract_index_list(a0, a1, a2);
        var line: u8[>..] = [];
        line.append("@@case p007 ");
        line.append("{\"v\":");
        card_write_0(line, v);
        line.push('}');
        line.push('\n');
        write_stdout(line);
    }
    {
        let a0: i64[] = [1, 2, 3];
        let a1: i64[] = [1, 2, 3];
        let a2: i64[] = [1, 2, 3];
        let v = solve_extract_index_list(a0, a1, a2);
        var line: u8[>..] = [];
        line.append("@@case p008 ");
        line.append("{\"v\":");
        card_write_0(line, v);
        line.push('}');
        line.push('\n');
        write_stdout(line);
    }
    {
        let a0: i64[] = [10, 20, 30];
        let a1: i64[] = [0, 10];
        let a2: i64[] = [10, 15, 20];
        let v = solve_extract_index_list(a0, a1, a2);
        var line: u8[>..] = [];
        line.append("@@case p009 ");
        line.append("{\"v\":");
        card_write_0(line, v);
        line.push('}');
        line.push('\n');
        write_stdout(line);
    }
    {
        let a0: i64[] = [10, 20];
        let a1: i64[] = [10, 20];
        let a2: i64[] = [10, 20];
        let v = solve_extract_index_list(a0, a1, a2);
        var line: u8[>..] = [];
        line.append("@@case p010 ");
        line.append("{\"v\":");
        card_write_0(line, v);
        line.push('}');
        line.push('\n');
        write_stdout(line);
    }
    {
        let a0: i64[] = [2, 3, 4, 5];
        let a1: i64[] = [9, 8, 7, 6, 5];
        let a2: i64[] = [6, 7, 8];
        let v = solve_extract_index_list(a0, a1, a2);
        var line: u8[>..] = [];
        line.append("@@case p011 ");
        line.append("{\"v\":");
        card_write_0(line, v);
        line.push('}');
        line.push('\n');
        write_stdout(line);
    }
    {
        let a0: i64[] = [10, 20, 30];
        let a1: i64[] = [0, 5, 10];
        let a2: i64[] = [10, 15, 20];
        let v = solve_extract_index_list(a0, a1, a2);
        var line: u8[>..] = [];
        line.append("@@case p012 ");
        line.append("{\"v\":");
        card_write_0(line, v);
        line.push('}');
        line.push('\n');
        write_stdout(line);
    }
    {
        let a0: i64[] = [10, 20, 30];
        let a1: i64[] = [0, 5, 10];
        let a2: i64[] = [10, 20, 30];
        let v = solve_extract_index_list(a0, a1, a2);
        var line: u8[>..] = [];
        line.append("@@case p013 ");
        line.append("{\"v\":");
        card_write_0(line, v);
        line.push('}');
        line.push('\n');
        write_stdout(line);
    }
    {
        let a0: i64[] = [1, 2, 4, 5];
        let a1: i64[] = [1, 2, 4, 5];
        let a2: i64[] = [9, 8, 7, 6, 5, 9];
        let v = solve_extract_index_list(a0, a1, a2);
        var line: u8[>..] = [];
        line.append("@@case p014 ");
        line.append("{\"v\":");
        card_write_0(line, v);
        line.push('}');
        line.push('\n');
        write_stdout(line);
    }
    {
        let a0: i64[] = [2, 3, 4, 5];
        let a1: i64[] = [2, 3, 4, 5];
        let a2: i64[] = [9, 8, 7, 6, 5, 6];
        let v = solve_extract_index_list(a0, a1, a2);
        var line: u8[>..] = [];
        line.append("@@case p015 ");
        line.append("{\"v\":");
        card_write_0(line, v);
        line.push('}');
        line.push('\n');
        write_stdout(line);
    }
    {
        let a0: i64[] = [2, 3, 4, 5];
        let a1: i64[] = [9, 8, 7, 6, 5, 6];
        let a2: i64[] = [2, 3, 4, 5];
        let v = solve_extract_index_list(a0, a1, a2);
        var line: u8[>..] = [];
        line.append("@@case p016 ");
        line.append("{\"v\":");
        card_write_0(line, v);
        line.push('}');
        line.push('\n');
        write_stdout(line);
    }
    {
        let a0: i64[] = [-20, 20, 30];
        let a1: i64[] = [5, 10, 10];
        let a2: i64[] = [-20, 20, 30];
        let v = solve_extract_index_list(a0, a1, a2);
        var line: u8[>..] = [];
        line.append("@@case p017 ");
        line.append("{\"v\":");
        card_write_0(line, v);
        line.push('}');
        line.push('\n');
        write_stdout(line);
    }
    {
        let a0: i64[] = [1, 2, 3, 4, 5];
        let a1: i64[] = [8, 7, 6, 5];
        let a2: i64[] = [6, 7, 8, 9, 10];
        let v = solve_extract_index_list(a0, a1, a2);
        var line: u8[>..] = [];
        line.append("@@case p018 ");
        line.append("{\"v\":");
        card_write_0(line, v);
        line.push('}');
        line.push('\n');
        write_stdout(line);
    }
    {
        let a0: i64[] = [10, 20, 30];
        let a1: i64[] = [0, 5, 10, 10];
        let a2: i64[] = [0, 5, 10, 10];
        let v = solve_extract_index_list(a0, a1, a2);
        var line: u8[>..] = [];
        line.append("@@case p019 ");
        line.append("{\"v\":");
        card_write_0(line, v);
        line.push('}');
        line.push('\n');
        write_stdout(line);
    }
    {
        let a0: i64[] = [1, 2, 4, 5];
        let a1: i64[] = [1, 2, 4, 5];
        let a2: i64[] = [9, 8, 7, 6, 5, 9, 9];
        let v = solve_extract_index_list(a0, a1, a2);
        var line: u8[>..] = [];
        line.append("@@case p020 ");
        line.append("{\"v\":");
        card_write_0(line, v);
        line.push('}');
        line.push('\n');
        write_stdout(line);
    }
    {
        let a0: i64[] = [1, 2, 3, 4, 5];
        let a1: i64[] = [9, 8, 7, 6, 5];
        let a2: i64[] = [6, 7, 8, 9, 10];
        let v = solve_extract_index_list(a0, a1, a2);
        var line: u8[>..] = [];
        line.append("@@case p021 ");
        line.append("{\"v\":");
        card_write_0(line, v);
        line.push('}');
        line.push('\n');
        write_stdout(line);
    }
    {
        let a0: i64[] = [10, 20, 31];
        let a1: i64[] = [0, 5, 10];
        let a2: i64[] = [10, 15, 15, 20, 20];
        let v = solve_extract_index_list(a0, a1, a2);
        var line: u8[>..] = [];
        line.append("@@case p022 ");
        line.append("{\"v\":");
        card_write_0(line, v);
        line.push('}');
        line.push('\n');
        write_stdout(line);
    }
    {
        let a0: i64[] = [10, 20, 30];
        let a1: i64[] = [0, 5, 10, 10];
        let a2: i64[] = [10, 19, 15, 20];
        let v = solve_extract_index_list(a0, a1, a2);
        var line: u8[>..] = [];
        line.append("@@case p023 ");
        line.append("{\"v\":");
        card_write_0(line, v);
        line.push('}');
        line.push('\n');
        write_stdout(line);
    }
    {
        let a0: i64[] = [1, 2, 3, 4, 5];
        let a1: i64[] = [6, 7, 8, 9, 10];
        let a2: i64[] = [9, 8, 7, 6, 5];
        let v = solve_extract_index_list(a0, a1, a2);
        var line: u8[>..] = [];
        line.append("@@case p024 ");
        line.append("{\"v\":");
        card_write_0(line, v);
        line.push('}');
        line.push('\n');
        write_stdout(line);
    }
    {
        let a0: i64[] = [2, 3, 4, 5, 3];
        let a1: i64[] = [9, 8, 7, 6, 5, 6];
        let a2: i64[] = [2, 3, 4, 5, 3];
        let v = solve_extract_index_list(a0, a1, a2);
        var line: u8[>..] = [];
        line.append("@@case p025 ");
        line.append("{\"v\":");
        card_write_0(line, v);
        line.push('}');
        line.push('\n');
        write_stdout(line);
    }
    {
        let a0: i64[] = [2, 6, 8, 7, 8];
        let a1: i64[] = [2, 6, 8, 7, 8];
        let a2: i64[] = [9, 8, 7, 6, -54];
        let v = solve_extract_index_list(a0, a1, a2);
        var line: u8[>..] = [];
        line.append("@@case p026 ");
        line.append("{\"v\":");
        card_write_0(line, v);
        line.push('}');
        line.push('\n');
        write_stdout(line);
    }
    {
        let a0: i64[] = [10, 10, 20, 30];
        let a1: i64[] = [10, 15, 15];
        let a2: i64[] = [10, 15, 15];
        let v = solve_extract_index_list(a0, a1, a2);
        var line: u8[>..] = [];
        line.append("@@case p027 ");
        line.append("{\"v\":");
        card_write_0(line, v);
        line.push('}');
        line.push('\n');
        write_stdout(line);
    }
    flush_stdout();
}
