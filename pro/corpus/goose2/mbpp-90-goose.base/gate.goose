// canary: sprint-corpus-dbc00910-bccd-402b-9106-fe0066cfdc77
import os;
import json;
import .solution;
fn card_write_0(out: u8[>..]&, v: const u8[][]&) {
    out.push('[');
    for item, i in v {
        if i != 0 { out.push(','); }
        json::format_string(out, item);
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
        let a0: u8[][] = ["python", "PHP", "bigdata"];
        let v = solve_len_log(a0);
        var line: u8[>..] = [];
        line.append("@@case p000 ");
        line.append("{\"v\":");
        json::format_int(line, v);
        line.push('}');
        if !card_valid_utf8(line) {
            write_stdout("@@case p000 {\x22x\x22:\x22invalid UTF-8 in return value\x22}\x0a");
        } else {
            line.push('\n');
            write_stdout(line);
        }
    }
    {
        let a0: u8[][] = ["a", "ab", "abc"];
        let v = solve_len_log(a0);
        var line: u8[>..] = [];
        line.append("@@case p001 ");
        line.append("{\"v\":");
        json::format_int(line, v);
        line.push('}');
        if !card_valid_utf8(line) {
            write_stdout("@@case p001 {\x22x\x22:\x22invalid UTF-8 in return value\x22}\x0a");
        } else {
            line.push('\n');
            write_stdout(line);
        }
    }
    {
        let a0: u8[][] = ["small", "big", "tall"];
        let v = solve_len_log(a0);
        var line: u8[>..] = [];
        line.append("@@case p002 ");
        line.append("{\"v\":");
        json::format_int(line, v);
        line.push('}');
        if !card_valid_utf8(line) {
            write_stdout("@@case p002 {\x22x\x22:\x22invalid UTF-8 in return value\x22}\x0a");
        } else {
            line.push('\n');
            write_stdout(line);
        }
    }
    {
        let a0: u8[][] = ["Longest"];
        let v = solve_len_log(a0);
        var line: u8[>..] = [];
        line.append("@@case p003 ");
        line.append("{\"v\":");
        json::format_int(line, v);
        line.push('}');
        if !card_valid_utf8(line) {
            write_stdout("@@case p003 {\x22x\x22:\x22invalid UTF-8 in return value\x22}\x0a");
        } else {
            line.push('\n');
            write_stdout(line);
        }
    }
    {
        let a0: u8[][] = ["Longest", "length"];
        let v = solve_len_log(a0);
        var line: u8[>..] = [];
        line.append("@@case p004 ");
        line.append("{\"v\":");
        json::format_int(line, v);
        line.push('}');
        if !card_valid_utf8(line) {
            write_stdout("@@case p004 {\x22x\x22:\x22invalid UTF-8 in return value\x22}\x0a");
        } else {
            line.push('\n');
            write_stdout(line);
        }
    }
    {
        let a0: u8[][] = ["Longest", "word", "length"];
        let v = solve_len_log(a0);
        var line: u8[>..] = [];
        line.append("@@case p005 ");
        line.append("{\"v\":");
        json::format_int(line, v);
        line.push('}');
        if !card_valid_utf8(line) {
            write_stdout("@@case p005 {\x22x\x22:\x22invalid UTF-8 in return value\x22}\x0a");
        } else {
            line.push('\n');
            write_stdout(line);
        }
    }
    {
        let a0: u8[][] = ["Longest", "length", "Longest"];
        let v = solve_len_log(a0);
        var line: u8[>..] = [];
        line.append("@@case p006 ");
        line.append("{\"v\":");
        json::format_int(line, v);
        line.push('}');
        if !card_valid_utf8(line) {
            write_stdout("@@case p006 {\x22x\x22:\x22invalid UTF-8 in return value\x22}\x0a");
        } else {
            line.push('\n');
            write_stdout(line);
        }
    }
    {
        let a0: u8[][] = ["Lot", "word", "length", "word"];
        let v = solve_len_log(a0);
        var line: u8[>..] = [];
        line.append("@@case p007 ");
        line.append("{\"v\":");
        json::format_int(line, v);
        line.push('}');
        if !card_valid_utf8(line) {
            write_stdout("@@case p007 {\x22x\x22:\x22invalid UTF-8 in return value\x22}\x0a");
        } else {
            line.push('\n');
            write_stdout(line);
        }
    }
    {
        let a0: u8[][] = ["leth", "LongestThis", "Longest"];
        let v = solve_len_log(a0);
        var line: u8[>..] = [];
        line.append("@@case p008 ");
        line.append("{\"v\":");
        json::format_int(line, v);
        line.push('}');
        if !card_valid_utf8(line) {
            write_stdout("@@case p008 {\x22x\x22:\x22invalid UTF-8 in return value\x22}\x0a");
        } else {
            line.push('\n');
            write_stdout(line);
        }
    }
    {
        let a0: u8[][] = ["Longest", "word", "length", "word"];
        let v = solve_len_log(a0);
        var line: u8[>..] = [];
        line.append("@@case p009 ");
        line.append("{\"v\":");
        json::format_int(line, v);
        line.push('}');
        if !card_valid_utf8(line) {
            write_stdout("@@case p009 {\x22x\x22:\x22invalid UTF-8 in return value\x22}\x0a");
        } else {
            line.push('\n');
            write_stdout(line);
        }
    }
    {
        let a0: u8[][] = ["length", "LongestThis", "Longest"];
        let v = solve_len_log(a0);
        var line: u8[>..] = [];
        line.append("@@case p010 ");
        line.append("{\"v\":");
        json::format_int(line, v);
        line.push('}');
        if !card_valid_utf8(line) {
            write_stdout("@@case p010 {\x22x\x22:\x22invalid UTF-8 in return value\x22}\x0a");
        } else {
            line.push('\n');
            write_stdout(line);
        }
    }
    {
        let a0: u8[][] = ["Longest", "word", "length", "Longest"];
        let v = solve_len_log(a0);
        var line: u8[>..] = [];
        line.append("@@case p011 ");
        line.append("{\"v\":");
        json::format_int(line, v);
        line.push('}');
        if !card_valid_utf8(line) {
            write_stdout("@@case p011 {\x22x\x22:\x22invalid UTF-8 in return value\x22}\x0a");
        } else {
            line.push('\n');
            write_stdout(line);
        }
    }
    {
        let a0: u8[][] = ["LLot", "word", "length", "word", "word"];
        let v = solve_len_log(a0);
        var line: u8[>..] = [];
        line.append("@@case p012 ");
        line.append("{\"v\":");
        json::format_int(line, v);
        line.push('}');
        if !card_valid_utf8(line) {
            write_stdout("@@case p012 {\x22x\x22:\x22invalid UTF-8 in return value\x22}\x0a");
        } else {
            line.push('\n');
            write_stdout(line);
        }
    }
    {
        let a0: u8[][] = ["LLot", "word", "length", "word", "panda"];
        let v = solve_len_log(a0);
        var line: u8[>..] = [];
        line.append("@@case p013 ");
        line.append("{\"v\":");
        json::format_int(line, v);
        line.push('}');
        if !card_valid_utf8(line) {
            write_stdout("@@case p013 {\x22x\x22:\x22invalid UTF-8 in return value\x22}\x0a");
        } else {
            line.push('\n');
            write_stdout(line);
        }
    }
    {
        let a0: u8[][] = ["Longest", "Lonngest", "length", "Longest"];
        let v = solve_len_log(a0);
        var line: u8[>..] = [];
        line.append("@@case p014 ");
        line.append("{\"v\":");
        json::format_int(line, v);
        line.push('}');
        if !card_valid_utf8(line) {
            write_stdout("@@case p014 {\x22x\x22:\x22invalid UTF-8 in return value\x22}\x0a");
        } else {
            line.push('\n');
            write_stdout(line);
        }
    }
    {
        let a0: u8[][] = ["Lonpgest", "monkey", "", "length", "length"];
        let v = solve_len_log(a0);
        var line: u8[>..] = [];
        line.append("@@case p015 ");
        line.append("{\"v\":");
        json::format_int(line, v);
        line.push('}');
        if !card_valid_utf8(line) {
            write_stdout("@@case p015 {\x22x\x22:\x22invalid UTF-8 in return value\x22}\x0a");
        } else {
            line.push('\n');
            write_stdout(line);
        }
    }
    {
        let a0: u8[][] = ["fox", "LongestThis", "Longsest", "example"];
        let v = solve_len_log(a0);
        var line: u8[>..] = [];
        line.append("@@case p016 ");
        line.append("{\"v\":");
        json::format_int(line, v);
        line.push('}');
        if !card_valid_utf8(line) {
            write_stdout("@@case p016 {\x22x\x22:\x22invalid UTF-8 in return value\x22}\x0a");
        } else {
            line.push('\n');
            write_stdout(line);
        }
    }
    {
        let a0: u8[][] = ["zera", "Lot", "word", "length", "word", "zera"];
        let v = solve_len_log(a0);
        var line: u8[>..] = [];
        line.append("@@case p017 ");
        line.append("{\"v\":");
        json::format_int(line, v);
        line.push('}');
        if !card_valid_utf8(line) {
            write_stdout("@@case p017 {\x22x\x22:\x22invalid UTF-8 in return value\x22}\x0a");
        } else {
            line.push('\n');
            write_stdout(line);
        }
    }
    {
        let a0: u8[][] = ["lgth", "Longest", "length", "Longest", "length"];
        let v = solve_len_log(a0);
        var line: u8[>..] = [];
        line.append("@@case p018 ");
        line.append("{\"v\":");
        json::format_int(line, v);
        line.push('}');
        if !card_valid_utf8(line) {
            write_stdout("@@case p018 {\x22x\x22:\x22invalid UTF-8 in return value\x22}\x0a");
        } else {
            line.push('\n');
            write_stdout(line);
        }
    }
    {
        let a0: u8[][] = ["Longest", "word", "length", "Longest", "Longest"];
        let v = solve_len_log(a0);
        var line: u8[>..] = [];
        line.append("@@case p019 ");
        line.append("{\"v\":");
        json::format_int(line, v);
        line.push('}');
        if !card_valid_utf8(line) {
            write_stdout("@@case p019 {\x22x\x22:\x22invalid UTF-8 in return value\x22}\x0a");
        } else {
            line.push('\n');
            write_stdout(line);
        }
    }
    {
        let a0: u8[][] = ["leth", "LongestThis", "leelephantth", "Longest"];
        let v = solve_len_log(a0);
        var line: u8[>..] = [];
        line.append("@@case p020 ");
        line.append("{\"v\":");
        json::format_int(line, v);
        line.push('}');
        if !card_valid_utf8(line) {
            write_stdout("@@case p020 {\x22x\x22:\x22invalid UTF-8 in return value\x22}\x0a");
        } else {
            line.push('\n');
            write_stdout(line);
        }
    }
    {
        let a0: u8[][] = ["lgth", "Longest", "length", "Longest", "length", "Longest"];
        let v = solve_len_log(a0);
        var line: u8[>..] = [];
        line.append("@@case p021 ");
        line.append("{\"v\":");
        json::format_int(line, v);
        line.push('}');
        if !card_valid_utf8(line) {
            write_stdout("@@case p021 {\x22x\x22:\x22invalid UTF-8 in return value\x22}\x0a");
        } else {
            line.push('\n');
            write_stdout(line);
        }
    }
    {
        let a0: u8[][] = ["This", "is", "", "a", "complex", "example", "to", "test", "the"];
        let v = solve_len_log(a0);
        var line: u8[>..] = [];
        line.append("@@case p022 ");
        line.append("{\"v\":");
        json::format_int(line, v);
        line.push('}');
        if !card_valid_utf8(line) {
            write_stdout("@@case p022 {\x22x\x22:\x22invalid UTF-8 in return value\x22}\x0a");
        } else {
            line.push('\n');
            write_stdout(line);
        }
    }
    {
        let a0: u8[][] = ["Longest", "word", "Lonpgest", "length", "Longest", "Longest"];
        let v = solve_len_log(a0);
        var line: u8[>..] = [];
        line.append("@@case p023 ");
        line.append("{\"v\":");
        json::format_int(line, v);
        line.push('}');
        if !card_valid_utf8(line) {
            write_stdout("@@case p023 {\x22x\x22:\x22invalid UTF-8 in return value\x22}\x0a");
        } else {
            line.push('\n');
            write_stdout(line);
        }
    }
    {
        let a0: u8[][] = ["This", "a", "example", "to", "test", "thte", "function", "a", "a"];
        let v = solve_len_log(a0);
        var line: u8[>..] = [];
        line.append("@@case p024 ");
        line.append("{\"v\":");
        json::format_int(line, v);
        line.push('}');
        if !card_valid_utf8(line) {
            write_stdout("@@case p024 {\x22x\x22:\x22invalid UTF-8 in return value\x22}\x0a");
        } else {
            line.push('\n');
            write_stdout(line);
        }
    }
    {
        let a0: u8[][] = ["is", "a", "complex", "", "to", "test", "the", "function", "a", "a"];
        let v = solve_len_log(a0);
        var line: u8[>..] = [];
        line.append("@@case p025 ");
        line.append("{\"v\":");
        json::format_int(line, v);
        line.push('}');
        if !card_valid_utf8(line) {
            write_stdout("@@case p025 {\x22x\x22:\x22invalid UTF-8 in return value\x22}\x0a");
        } else {
            line.push('\n');
            write_stdout(line);
        }
    }
    {
        let a0: u8[][] = ["is", "a", "complex", "word", "to", "test", "the", "function", "a", "a"];
        let v = solve_len_log(a0);
        var line: u8[>..] = [];
        line.append("@@case p026 ");
        line.append("{\"v\":");
        json::format_int(line, v);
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
