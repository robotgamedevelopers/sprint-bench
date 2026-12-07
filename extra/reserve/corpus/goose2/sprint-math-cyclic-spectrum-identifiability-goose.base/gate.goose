// canary: sprint-corpus-75f9969b-b6ba-421d-9154-a17ce2ec79d0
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
fn card_valid_utf8(s: u8[:]) -> bool {
    var i = 0;
    while i < s.len {
        let first = s[i];
        i += 1;
        if first < 0x80 { continue; }
        if first < 0xC2 || first > 0xF4 { return false; }
        var remaining = 1;
        var low = 0x80;
        var high = 0xBF;
        if first >= 0xF0 {
            remaining = 3;
            if first == 0xF0 { low = 0x90; }
            if first == 0xF4 { high = 0x8F; }
        } else if first >= 0xE0 {
            remaining = 2;
            if first == 0xE0 { low = 0xA0; }
            if first == 0xED { high = 0x9F; }
        }
        if remaining > s.len - i { return false; }
        var j = 0;
        while j < remaining {
            let b = s[i + j] as i64;
            if b < low || b > high { return false; }
            low = 0x80;
            high = 0xBF;
            j += 1;
        }
        i += remaining;
    }
    return true;
}
fn main() {
    {
        let a0: i64 = 2;
        let a1: i64[] = [1, 1, 1, 0];
        let v = solve_cyclic_fibers(a0, a1);
        var line: u8[>..] = [];
        line.append("@@case one ");
        line.append("{\"v\":");
        json::format_string(line, v);
        line.push('}');
        if !card_valid_utf8(line) {
            write_stdout("@@case one {\x22x\x22:\x22invalid UTF-8 in return value\x22}\x0a");
        } else {
            line.push('\n');
            write_stdout(line);
        }
    }
    {
        let a0: i64 = 1;
        let a1: i64[] = [3, 2];
        let v = solve_cyclic_fibers(a0, a1);
        var line: u8[>..] = [];
        line.append("@@case several ");
        line.append("{\"v\":");
        json::format_string(line, v);
        line.push('}');
        if !card_valid_utf8(line) {
            write_stdout("@@case several {\x22x\x22:\x22invalid UTF-8 in return value\x22}\x0a");
        } else {
            line.push('\n');
            write_stdout(line);
        }
    }
    {
        let a0: i64 = 2;
        let a1: i64[] = [1, 1, 0, 2];
        let v = solve_cyclic_fibers(a0, a1);
        var line: u8[>..] = [];
        line.append("@@case inconsistent ");
        line.append("{\"v\":");
        json::format_string(line, v);
        line.push('}');
        if !card_valid_utf8(line) {
            write_stdout("@@case inconsistent {\x22x\x22:\x22invalid UTF-8 in return value\x22}\x0a");
        } else {
            line.push('\n');
            write_stdout(line);
        }
    }
    flush_stdout();
}
