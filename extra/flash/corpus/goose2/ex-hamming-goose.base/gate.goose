// canary: sprint-corpus-74c42cea-4d24-485c-9ae5-76d258b25f83
import os;
import json;
import .solution;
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
        let a0: u8[] = "";
        let a1: u8[] = "";
        let v, ok = solve_distance(a0, a1);
        var line: u8[>..] = [];
        line.append("@@case p001 ");
        if ok {
            line.append("{\"v\":");
            json::format_int(line, v);
            line.push('}');
        } else { line.append("{\"e\":1}"); }
        if !card_valid_utf8(line) {
            write_stdout("@@case p001 {\x22x\x22:\x22invalid UTF-8 in return value\x22}\x0a");
        } else {
            line.push('\n');
            write_stdout(line);
        }
    }
    {
        let a0: u8[] = "A";
        let a1: u8[] = "A";
        let v, ok = solve_distance(a0, a1);
        var line: u8[>..] = [];
        line.append("@@case p002 ");
        if ok {
            line.append("{\"v\":");
            json::format_int(line, v);
            line.push('}');
        } else { line.append("{\"e\":1}"); }
        if !card_valid_utf8(line) {
            write_stdout("@@case p002 {\x22x\x22:\x22invalid UTF-8 in return value\x22}\x0a");
        } else {
            line.push('\n');
            write_stdout(line);
        }
    }
    {
        let a0: u8[] = "G";
        let a1: u8[] = "T";
        let v, ok = solve_distance(a0, a1);
        var line: u8[>..] = [];
        line.append("@@case p003 ");
        if ok {
            line.append("{\"v\":");
            json::format_int(line, v);
            line.push('}');
        } else { line.append("{\"e\":1}"); }
        if !card_valid_utf8(line) {
            write_stdout("@@case p003 {\x22x\x22:\x22invalid UTF-8 in return value\x22}\x0a");
        } else {
            line.push('\n');
            write_stdout(line);
        }
    }
    {
        let a0: u8[] = "GGACTGAAATCTG";
        let a1: u8[] = "GGACTGAAATCTG";
        let v, ok = solve_distance(a0, a1);
        var line: u8[>..] = [];
        line.append("@@case p004 ");
        if ok {
            line.append("{\"v\":");
            json::format_int(line, v);
            line.push('}');
        } else { line.append("{\"e\":1}"); }
        if !card_valid_utf8(line) {
            write_stdout("@@case p004 {\x22x\x22:\x22invalid UTF-8 in return value\x22}\x0a");
        } else {
            line.push('\n');
            write_stdout(line);
        }
    }
    {
        let a0: u8[] = "GGACGGATTCTG";
        let a1: u8[] = "AGGACGGATTCT";
        let v, ok = solve_distance(a0, a1);
        var line: u8[>..] = [];
        line.append("@@case p005 ");
        if ok {
            line.append("{\"v\":");
            json::format_int(line, v);
            line.push('}');
        } else { line.append("{\"e\":1}"); }
        if !card_valid_utf8(line) {
            write_stdout("@@case p005 {\x22x\x22:\x22invalid UTF-8 in return value\x22}\x0a");
        } else {
            line.push('\n');
            write_stdout(line);
        }
    }
    {
        let a0: u8[] = "AATG";
        let a1: u8[] = "AAA";
        let v, ok = solve_distance(a0, a1);
        var line: u8[>..] = [];
        line.append("@@case p006 ");
        if ok {
            line.append("{\"v\":");
            json::format_int(line, v);
            line.push('}');
        } else { line.append("{\"e\":1}"); }
        if !card_valid_utf8(line) {
            write_stdout("@@case p006 {\x22x\x22:\x22invalid UTF-8 in return value\x22}\x0a");
        } else {
            line.push('\n');
            write_stdout(line);
        }
    }
    {
        let a0: u8[] = "ATA";
        let a1: u8[] = "AGTG";
        let v, ok = solve_distance(a0, a1);
        var line: u8[>..] = [];
        line.append("@@case p007 ");
        if ok {
            line.append("{\"v\":");
            json::format_int(line, v);
            line.push('}');
        } else { line.append("{\"e\":1}"); }
        if !card_valid_utf8(line) {
            write_stdout("@@case p007 {\x22x\x22:\x22invalid UTF-8 in return value\x22}\x0a");
        } else {
            line.push('\n');
            write_stdout(line);
        }
    }
    {
        let a0: u8[] = "";
        let a1: u8[] = "G";
        let v, ok = solve_distance(a0, a1);
        var line: u8[>..] = [];
        line.append("@@case p008 ");
        if ok {
            line.append("{\"v\":");
            json::format_int(line, v);
            line.push('}');
        } else { line.append("{\"e\":1}"); }
        if !card_valid_utf8(line) {
            write_stdout("@@case p008 {\x22x\x22:\x22invalid UTF-8 in return value\x22}\x0a");
        } else {
            line.push('\n');
            write_stdout(line);
        }
    }
    {
        let a0: u8[] = "G";
        let a1: u8[] = "";
        let v, ok = solve_distance(a0, a1);
        var line: u8[>..] = [];
        line.append("@@case p009 ");
        if ok {
            line.append("{\"v\":");
            json::format_int(line, v);
            line.push('}');
        } else { line.append("{\"e\":1}"); }
        if !card_valid_utf8(line) {
            write_stdout("@@case p009 {\x22x\x22:\x22invalid UTF-8 in return value\x22}\x0a");
        } else {
            line.push('\n');
            write_stdout(line);
        }
    }
    flush_stdout();
}
