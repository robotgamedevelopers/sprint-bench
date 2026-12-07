// canary: sprint-corpus-8abd812b-2708-4200-97c9-d69bbebfe976
import os;
import json;
import .solution;
fn main() {
    {
        let a0: i64 = 10;
        let a1: i64 = 20;
        let v = solve_rectangle_area(a0, a1);
        var line: u8[>..] = [];
        line.append("@@case p000 ");
        line.append("{\"v\":");
        json::format_int(line, v);
        line.push('}');
        line.push('\n');
        write_stdout(line);
    }
    {
        let a0: i64 = 10;
        let a1: i64 = 5;
        let v = solve_rectangle_area(a0, a1);
        var line: u8[>..] = [];
        line.append("@@case p001 ");
        line.append("{\"v\":");
        json::format_int(line, v);
        line.push('}');
        line.push('\n');
        write_stdout(line);
    }
    {
        let a0: i64 = 4;
        let a1: i64 = 2;
        let v = solve_rectangle_area(a0, a1);
        var line: u8[>..] = [];
        line.append("@@case p002 ");
        line.append("{\"v\":");
        json::format_int(line, v);
        line.push('}');
        line.push('\n');
        write_stdout(line);
    }
    flush_stdout();
}
