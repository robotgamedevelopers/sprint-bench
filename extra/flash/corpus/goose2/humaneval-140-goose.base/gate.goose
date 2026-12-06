// canary: sprint-corpus-3cf0b093-0efa-41a8-90d2-447e922f50c3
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
        let a0: u8[] = "Example";
        let v = solve_fix_spaces(a0);
        var line: u8[>..] = [];
        line.append("@@case p000 ");
        line.append("{\"v\":");
        json::format_string(line, v);
        line.push('}');
        if !card_valid_utf8(line) {
            write_stdout("@@case p000 {\x22x\x22:\x22invalid UTF-8 in return value\x22}\x0a");
        } else {
            line.push('\n');
            write_stdout(line);
        }
    }
    {
        let a0: u8[] = "Mudasir Hanif ";
        let v = solve_fix_spaces(a0);
        var line: u8[>..] = [];
        line.append("@@case p001 ");
        line.append("{\"v\":");
        json::format_string(line, v);
        line.push('}');
        if !card_valid_utf8(line) {
            write_stdout("@@case p001 {\x22x\x22:\x22invalid UTF-8 in return value\x22}\x0a");
        } else {
            line.push('\n');
            write_stdout(line);
        }
    }
    {
        let a0: u8[] = "Yellow Yellow  Dirty  Fellow";
        let v = solve_fix_spaces(a0);
        var line: u8[>..] = [];
        line.append("@@case p002 ");
        line.append("{\"v\":");
        json::format_string(line, v);
        line.push('}');
        if !card_valid_utf8(line) {
            write_stdout("@@case p002 {\x22x\x22:\x22invalid UTF-8 in return value\x22}\x0a");
        } else {
            line.push('\n');
            write_stdout(line);
        }
    }
    {
        let a0: u8[] = "Exa   mple";
        let v = solve_fix_spaces(a0);
        var line: u8[>..] = [];
        line.append("@@case p003 ");
        line.append("{\"v\":");
        json::format_string(line, v);
        line.push('}');
        if !card_valid_utf8(line) {
            write_stdout("@@case p003 {\x22x\x22:\x22invalid UTF-8 in return value\x22}\x0a");
        } else {
            line.push('\n');
            write_stdout(line);
        }
    }
    {
        let a0: u8[] = "   Exa 1 2 2 mple";
        let v = solve_fix_spaces(a0);
        var line: u8[>..] = [];
        line.append("@@case p004 ");
        line.append("{\"v\":");
        json::format_string(line, v);
        line.push('}');
        if !card_valid_utf8(line) {
            write_stdout("@@case p004 {\x22x\x22:\x22invalid UTF-8 in return value\x22}\x0a");
        } else {
            line.push('\n');
            write_stdout(line);
        }
    }
    {
        let a0: u8[] = "";
        let v = solve_fix_spaces(a0);
        var line: u8[>..] = [];
        line.append("@@case p005 ");
        line.append("{\"v\":");
        json::format_string(line, v);
        line.push('}');
        if !card_valid_utf8(line) {
            write_stdout("@@case p005 {\x22x\x22:\x22invalid UTF-8 in return value\x22}\x0a");
        } else {
            line.push('\n');
            write_stdout(line);
        }
    }
    {
        let a0: u8[] = "2";
        let v = solve_fix_spaces(a0);
        var line: u8[>..] = [];
        line.append("@@case p006 ");
        line.append("{\"v\":");
        json::format_string(line, v);
        line.push('}');
        if !card_valid_utf8(line) {
            write_stdout("@@case p006 {\x22x\x22:\x22invalid UTF-8 in return value\x22}\x0a");
        } else {
            line.push('\n');
            write_stdout(line);
        }
    }
    {
        let a0: u8[] = "1";
        let v = solve_fix_spaces(a0);
        var line: u8[>..] = [];
        line.append("@@case p007 ");
        line.append("{\"v\":");
        json::format_string(line, v);
        line.push('}');
        if !card_valid_utf8(line) {
            write_stdout("@@case p007 {\x22x\x22:\x22invalid UTF-8 in return value\x22}\x0a");
        } else {
            line.push('\n');
            write_stdout(line);
        }
    }
    {
        let a0: u8[] = "E";
        let v = solve_fix_spaces(a0);
        var line: u8[>..] = [];
        line.append("@@case p008 ");
        line.append("{\"v\":");
        json::format_string(line, v);
        line.push('}');
        if !card_valid_utf8(line) {
            write_stdout("@@case p008 {\x22x\x22:\x22invalid UTF-8 in return value\x22}\x0a");
        } else {
            line.push('\n');
            write_stdout(line);
        }
    }
    {
        let a0: u8[] = "R";
        let v = solve_fix_spaces(a0);
        var line: u8[>..] = [];
        line.append("@@case p009 ");
        line.append("{\"v\":");
        json::format_string(line, v);
        line.push('}');
        if !card_valid_utf8(line) {
            write_stdout("@@case p009 {\x22x\x22:\x22invalid UTF-8 in return value\x22}\x0a");
        } else {
            line.push('\n');
            write_stdout(line);
        }
    }
    {
        let a0: u8[] = "s";
        let v = solve_fix_spaces(a0);
        var line: u8[>..] = [];
        line.append("@@case p010 ");
        line.append("{\"v\":");
        json::format_string(line, v);
        line.push('}');
        if !card_valid_utf8(line) {
            write_stdout("@@case p010 {\x22x\x22:\x22invalid UTF-8 in return value\x22}\x0a");
        } else {
            line.push('\n');
            write_stdout(line);
        }
    }
    {
        let a0: u8[] = "3";
        let v = solve_fix_spaces(a0);
        var line: u8[>..] = [];
        line.append("@@case p011 ");
        line.append("{\"v\":");
        json::format_string(line, v);
        line.push('}');
        if !card_valid_utf8(line) {
            write_stdout("@@case p011 {\x22x\x22:\x22invalid UTF-8 in return value\x22}\x0a");
        } else {
            line.push('\n');
            write_stdout(line);
        }
    }
    {
        let a0: u8[] = "h";
        let v = solve_fix_spaces(a0);
        var line: u8[>..] = [];
        line.append("@@case p012 ");
        line.append("{\"v\":");
        json::format_string(line, v);
        line.push('}');
        if !card_valid_utf8(line) {
            write_stdout("@@case p012 {\x22x\x22:\x22invalid UTF-8 in return value\x22}\x0a");
        } else {
            line.push('\n');
            write_stdout(line);
        }
    }
    {
        let a0: u8[] = "T";
        let v = solve_fix_spaces(a0);
        var line: u8[>..] = [];
        line.append("@@case p013 ");
        line.append("{\"v\":");
        json::format_string(line, v);
        line.push('}');
        if !card_valid_utf8(line) {
            write_stdout("@@case p013 {\x22x\x22:\x22invalid UTF-8 in return value\x22}\x0a");
        } else {
            line.push('\n');
            write_stdout(line);
        }
    }
    {
        let a0: u8[] = "n";
        let v = solve_fix_spaces(a0);
        var line: u8[>..] = [];
        line.append("@@case p014 ");
        line.append("{\"v\":");
        json::format_string(line, v);
        line.push('}');
        if !card_valid_utf8(line) {
            write_stdout("@@case p014 {\x22x\x22:\x22invalid UTF-8 in return value\x22}\x0a");
        } else {
            line.push('\n');
            write_stdout(line);
        }
    }
    {
        let a0: u8[] = " ";
        let v = solve_fix_spaces(a0);
        var line: u8[>..] = [];
        line.append("@@case p015 ");
        line.append("{\"v\":");
        json::format_string(line, v);
        line.push('}');
        if !card_valid_utf8(line) {
            write_stdout("@@case p015 {\x22x\x22:\x22invalid UTF-8 in return value\x22}\x0a");
        } else {
            line.push('\n');
            write_stdout(line);
        }
    }
    {
        let a0: u8[] = "m";
        let v = solve_fix_spaces(a0);
        var line: u8[>..] = [];
        line.append("@@case p016 ");
        line.append("{\"v\":");
        json::format_string(line, v);
        line.push('}');
        if !card_valid_utf8(line) {
            write_stdout("@@case p016 {\x22x\x22:\x22invalid UTF-8 in return value\x22}\x0a");
        } else {
            line.push('\n');
            write_stdout(line);
        }
    }
    {
        let a0: u8[] = "e";
        let v = solve_fix_spaces(a0);
        var line: u8[>..] = [];
        line.append("@@case p017 ");
        line.append("{\"v\":");
        json::format_string(line, v);
        line.push('}');
        if !card_valid_utf8(line) {
            write_stdout("@@case p017 {\x22x\x22:\x22invalid UTF-8 in return value\x22}\x0a");
        } else {
            line.push('\n');
            write_stdout(line);
        }
    }
    {
        let a0: u8[] = "a";
        let v = solve_fix_spaces(a0);
        var line: u8[>..] = [];
        line.append("@@case p018 ");
        line.append("{\"v\":");
        json::format_string(line, v);
        line.push('}');
        if !card_valid_utf8(line) {
            write_stdout("@@case p018 {\x22x\x22:\x22invalid UTF-8 in return value\x22}\x0a");
        } else {
            line.push('\n');
            write_stdout(line);
        }
    }
    {
        let a0: u8[] = "in";
        let v = solve_fix_spaces(a0);
        var line: u8[>..] = [];
        line.append("@@case p019 ");
        line.append("{\"v\":");
        json::format_string(line, v);
        line.push('}');
        if !card_valid_utf8(line) {
            write_stdout("@@case p019 {\x22x\x22:\x22invalid UTF-8 in return value\x22}\x0a");
        } else {
            line.push('\n');
            write_stdout(line);
        }
    }
    {
        let a0: u8[] = "   ";
        let v = solve_fix_spaces(a0);
        var line: u8[>..] = [];
        line.append("@@case p020 ");
        line.append("{\"v\":");
        json::format_string(line, v);
        line.push('}');
        if !card_valid_utf8(line) {
            write_stdout("@@case p020 {\x22x\x22:\x22invalid UTF-8 in return value\x22}\x0a");
        } else {
            line.push('\n');
            write_stdout(line);
        }
    }
    {
        let a0: u8[] = "gs";
        let v = solve_fix_spaces(a0);
        var line: u8[>..] = [];
        line.append("@@case p021 ");
        line.append("{\"v\":");
        json::format_string(line, v);
        line.push('}');
        if !card_valid_utf8(line) {
            write_stdout("@@case p021 {\x22x\x22:\x22invalid UTF-8 in return value\x22}\x0a");
        } else {
            line.push('\n');
            write_stdout(line);
        }
    }
    {
        let a0: u8[] = "  ";
        let v = solve_fix_spaces(a0);
        var line: u8[>..] = [];
        line.append("@@case p022 ");
        line.append("{\"v\":");
        json::format_string(line, v);
        line.push('}');
        if !card_valid_utf8(line) {
            write_stdout("@@case p022 {\x22x\x22:\x22invalid UTF-8 in return value\x22}\x0a");
        } else {
            line.push('\n');
            write_stdout(line);
        }
    }
    {
        let a0: u8[] = "11";
        let v = solve_fix_spaces(a0);
        var line: u8[>..] = [];
        line.append("@@case p023 ");
        line.append("{\"v\":");
        json::format_string(line, v);
        line.push('}');
        if !card_valid_utf8(line) {
            write_stdout("@@case p023 {\x22x\x22:\x22invalid UTF-8 in return value\x22}\x0a");
        } else {
            line.push('\n');
            write_stdout(line);
        }
    }
    {
        let a0: u8[] = "wo";
        let v = solve_fix_spaces(a0);
        var line: u8[>..] = [];
        line.append("@@case p024 ");
        line.append("{\"v\":");
        json::format_string(line, v);
        line.push('}');
        if !card_valid_utf8(line) {
            write_stdout("@@case p024 {\x22x\x22:\x22invalid UTF-8 in return value\x22}\x0a");
        } else {
            line.push('\n');
            write_stdout(line);
        }
    }
    {
        let a0: u8[] = "hh";
        let v = solve_fix_spaces(a0);
        var line: u8[>..] = [];
        line.append("@@case p025 ");
        line.append("{\"v\":");
        json::format_string(line, v);
        line.push('}');
        if !card_valid_utf8(line) {
            write_stdout("@@case p025 {\x22x\x22:\x22invalid UTF-8 in return value\x22}\x0a");
        } else {
            line.push('\n');
            write_stdout(line);
        }
    }
    {
        let a0: u8[] = "hs";
        let v = solve_fix_spaces(a0);
        var line: u8[>..] = [];
        line.append("@@case p026 ");
        line.append("{\"v\":");
        json::format_string(line, v);
        line.push('}');
        if !card_valid_utf8(line) {
            write_stdout("@@case p026 {\x22x\x22:\x22invalid UTF-8 in return value\x22}\x0a");
        } else {
            line.push('\n');
            write_stdout(line);
        }
    }
    {
        let a0: u8[] = "-E";
        let v = solve_fix_spaces(a0);
        var line: u8[>..] = [];
        line.append("@@case p027 ");
        line.append("{\"v\":");
        json::format_string(line, v);
        line.push('}');
        if !card_valid_utf8(line) {
            write_stdout("@@case p027 {\x22x\x22:\x22invalid UTF-8 in return value\x22}\x0a");
        } else {
            line.push('\n');
            write_stdout(line);
        }
    }
    {
        let a0: u8[] = "ss";
        let v = solve_fix_spaces(a0);
        var line: u8[>..] = [];
        line.append("@@case p028 ");
        line.append("{\"v\":");
        json::format_string(line, v);
        line.push('}');
        if !card_valid_utf8(line) {
            write_stdout("@@case p028 {\x22x\x22:\x22invalid UTF-8 in return value\x22}\x0a");
        } else {
            line.push('\n');
            write_stdout(line);
        }
    }
    flush_stdout();
}
