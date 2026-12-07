// canary: sprint-corpus-314de46b-786f-4667-9713-abab84200d14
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
        let a0: u8[] = "Python";
        let v = solve_toggle_string(a0);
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
        let a0: u8[] = "Pangram";
        let v = solve_toggle_string(a0);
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
        let a0: u8[] = "LIttLE";
        let v = solve_toggle_string(a0);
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
        let a0: u8[] = "";
        let v = solve_toggle_string(a0);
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
        let a0: u8[] = "vE";
        let v = solve_toggle_string(a0);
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
        let a0: u8[] = "uSB";
        let v = solve_toggle_string(a0);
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
        let a0: u8[] = "BuSB";
        let v = solve_toggle_string(a0);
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
        let a0: u8[] = "uBSBB";
        let v = solve_toggle_string(a0);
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
        let a0: u8[] = "JuPAx";
        let v = solve_toggle_string(a0);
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
        let a0: u8[] = "uBSBBB";
        let v = solve_toggle_string(a0);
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
        let a0: u8[] = "BaeeBa";
        let v = solve_toggle_string(a0);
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
        let a0: u8[] = "EzeJQlRM";
        let v = solve_toggle_string(a0);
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
        let a0: u8[] = "BuBSBBBB";
        let v = solve_toggle_string(a0);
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
        let a0: u8[] = "BeeBaaOMF";
        let v = solve_toggle_string(a0);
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
        let a0: u8[] = "ABCDEFGHIJKLTMNOYZ";
        let v = solve_toggle_string(a0);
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
        let a0: u8[] = "ABCDEFGHIJKLMSTUXYZ";
        let v = solve_toggle_string(a0);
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
        let a0: u8[] = "ABCDEFGHIJKLMSTUVWXYZ";
        let v = solve_toggle_string(a0);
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
        let a0: u8[] = "ABCDEFGHIJKLMNOPGQRYZ";
        let v = solve_toggle_string(a0);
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
        let a0: u8[] = "ABCDEFGHIJKLMNOPQRSTUV";
        let v = solve_toggle_string(a0);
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
        let a0: u8[] = "ABCDEFGHIJKLMNOPQRSTUVWXYZ";
        let v = solve_toggle_string(a0);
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
        let a0: u8[] = "ABCDEFGHIJKLMNOPQRSTUVHWXYZ";
        let v = solve_toggle_string(a0);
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
        let a0: u8[] = "ABCDEFGHIJKLMNOPGQRSTUVVHWXYZ";
        let v = solve_toggle_string(a0);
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
        let a0: u8[] = "ABCODHIJKLMNOPQRSTUVSTUVHWXYYZ";
        let v = solve_toggle_string(a0);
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
        let a0: u8[] = "BuSSABCODHIJKLMNOPQRSTUVHSTUVHWXYYZB";
        let v = solve_toggle_string(a0);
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
        let a0: u8[] = "BuSSABCODHIJKDLMNOPQRSTUVHSTUVHWXYYZB";
        let v = solve_toggle_string(a0);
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
        let a0: u8[] = "ABCDEFGHIJRABCDEFGHIJKLMNOPQRSTUVSTUVHWYX";
        let v = solve_toggle_string(a0);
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
        let a0: u8[] = "ABCDEFGHIJRABCDEFGHIJKLMNOPQRSTUVSTURVHWYX";
        let v = solve_toggle_string(a0);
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
    flush_stdout();
}
