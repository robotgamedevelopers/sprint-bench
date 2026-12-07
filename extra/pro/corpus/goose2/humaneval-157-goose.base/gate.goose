// canary: sprint-corpus-e1fe09e1-068c-4c6e-950b-a12b0939d7fa
import os;
import json;
import .solution;
fn main() {
    {
        let a0: i64 = 3;
        let a1: i64 = 4;
        let a2: i64 = 5;
        let v = solve_right_angle_triangle(a0, a1, a2);
        var line: u8[>..] = [];
        line.append("@@case p000 ");
        line.append("{\"v\":");
        json::format_bool(line, v);
        line.push('}');
        line.push('\n');
        write_stdout(line);
    }
    {
        let a0: i64 = 1;
        let a1: i64 = 2;
        let a2: i64 = 3;
        let v = solve_right_angle_triangle(a0, a1, a2);
        var line: u8[>..] = [];
        line.append("@@case p001 ");
        line.append("{\"v\":");
        json::format_bool(line, v);
        line.push('}');
        line.push('\n');
        write_stdout(line);
    }
    {
        let a0: i64 = 10;
        let a1: i64 = 6;
        let a2: i64 = 8;
        let v = solve_right_angle_triangle(a0, a1, a2);
        var line: u8[>..] = [];
        line.append("@@case p002 ");
        line.append("{\"v\":");
        json::format_bool(line, v);
        line.push('}');
        line.push('\n');
        write_stdout(line);
    }
    {
        let a0: i64 = 2;
        let a1: i64 = 2;
        let a2: i64 = 2;
        let v = solve_right_angle_triangle(a0, a1, a2);
        var line: u8[>..] = [];
        line.append("@@case p003 ");
        line.append("{\"v\":");
        json::format_bool(line, v);
        line.push('}');
        line.push('\n');
        write_stdout(line);
    }
    {
        let a0: i64 = 7;
        let a1: i64 = 24;
        let a2: i64 = 25;
        let v = solve_right_angle_triangle(a0, a1, a2);
        var line: u8[>..] = [];
        line.append("@@case p004 ");
        line.append("{\"v\":");
        json::format_bool(line, v);
        line.push('}');
        line.push('\n');
        write_stdout(line);
    }
    {
        let a0: i64 = 10;
        let a1: i64 = 5;
        let a2: i64 = 7;
        let v = solve_right_angle_triangle(a0, a1, a2);
        var line: u8[>..] = [];
        line.append("@@case p005 ");
        line.append("{\"v\":");
        json::format_bool(line, v);
        line.push('}');
        line.push('\n');
        write_stdout(line);
    }
    {
        let a0: i64 = 5;
        let a1: i64 = 12;
        let a2: i64 = 13;
        let v = solve_right_angle_triangle(a0, a1, a2);
        var line: u8[>..] = [];
        line.append("@@case p006 ");
        line.append("{\"v\":");
        json::format_bool(line, v);
        line.push('}');
        line.push('\n');
        write_stdout(line);
    }
    {
        let a0: i64 = 15;
        let a1: i64 = 8;
        let a2: i64 = 17;
        let v = solve_right_angle_triangle(a0, a1, a2);
        var line: u8[>..] = [];
        line.append("@@case p007 ");
        line.append("{\"v\":");
        json::format_bool(line, v);
        line.push('}');
        line.push('\n');
        write_stdout(line);
    }
    {
        let a0: i64 = 48;
        let a1: i64 = 55;
        let a2: i64 = 73;
        let v = solve_right_angle_triangle(a0, a1, a2);
        var line: u8[>..] = [];
        line.append("@@case p008 ");
        line.append("{\"v\":");
        json::format_bool(line, v);
        line.push('}');
        line.push('\n');
        write_stdout(line);
    }
    {
        let a0: i64 = 1;
        let a1: i64 = 1;
        let a2: i64 = 1;
        let v = solve_right_angle_triangle(a0, a1, a2);
        var line: u8[>..] = [];
        line.append("@@case p009 ");
        line.append("{\"v\":");
        json::format_bool(line, v);
        line.push('}');
        line.push('\n');
        write_stdout(line);
    }
    {
        let a0: i64 = 2;
        let a1: i64 = 2;
        let a2: i64 = 10;
        let v = solve_right_angle_triangle(a0, a1, a2);
        var line: u8[>..] = [];
        line.append("@@case p010 ");
        line.append("{\"v\":");
        json::format_bool(line, v);
        line.push('}');
        line.push('\n');
        write_stdout(line);
    }
    {
        let a0: i64 = 5;
        let a1: i64 = 3;
        let a2: i64 = 4;
        let v = solve_right_angle_triangle(a0, a1, a2);
        var line: u8[>..] = [];
        line.append("@@case p011 ");
        line.append("{\"v\":");
        json::format_bool(line, v);
        line.push('}');
        line.push('\n');
        write_stdout(line);
    }
    {
        let a0: i64 = 4;
        let a1: i64 = 5;
        let a2: i64 = 3;
        let v = solve_right_angle_triangle(a0, a1, a2);
        var line: u8[>..] = [];
        line.append("@@case p012 ");
        line.append("{\"v\":");
        json::format_bool(line, v);
        line.push('}');
        line.push('\n');
        write_stdout(line);
    }
    {
        let a0: i64 = 6;
        let a1: i64 = 8;
        let a2: i64 = 10;
        let v = solve_right_angle_triangle(a0, a1, a2);
        var line: u8[>..] = [];
        line.append("@@case p013 ");
        line.append("{\"v\":");
        json::format_bool(line, v);
        line.push('}');
        line.push('\n');
        write_stdout(line);
    }
    {
        let a0: i64 = 4;
        let a1: i64 = 7;
        let a2: i64 = 8;
        let v = solve_right_angle_triangle(a0, a1, a2);
        var line: u8[>..] = [];
        line.append("@@case p014 ");
        line.append("{\"v\":");
        json::format_bool(line, v);
        line.push('}');
        line.push('\n');
        write_stdout(line);
    }
    {
        let a0: i64 = 3;
        let a1: i64 = 5;
        let a2: i64 = 6;
        let v = solve_right_angle_triangle(a0, a1, a2);
        var line: u8[>..] = [];
        line.append("@@case p015 ");
        line.append("{\"v\":");
        json::format_bool(line, v);
        line.push('}');
        line.push('\n');
        write_stdout(line);
    }
    {
        let a0: i64 = 3;
        let a1: i64 = 4;
        let a2: i64 = 6;
        let v = solve_right_angle_triangle(a0, a1, a2);
        var line: u8[>..] = [];
        line.append("@@case p016 ");
        line.append("{\"v\":");
        json::format_bool(line, v);
        line.push('}');
        line.push('\n');
        write_stdout(line);
    }
    {
        let a0: i64 = 5;
        let a1: i64 = 4;
        let a2: i64 = 8;
        let v = solve_right_angle_triangle(a0, a1, a2);
        var line: u8[>..] = [];
        line.append("@@case p017 ");
        line.append("{\"v\":");
        json::format_bool(line, v);
        line.push('}');
        line.push('\n');
        write_stdout(line);
    }
    {
        let a0: i64 = 3;
        let a1: i64 = 5;
        let a2: i64 = 3;
        let v = solve_right_angle_triangle(a0, a1, a2);
        var line: u8[>..] = [];
        line.append("@@case p018 ");
        line.append("{\"v\":");
        json::format_bool(line, v);
        line.push('}');
        line.push('\n');
        write_stdout(line);
    }
    {
        let a0: i64 = 3;
        let a1: i64 = 8;
        let a2: i64 = 7;
        let v = solve_right_angle_triangle(a0, a1, a2);
        var line: u8[>..] = [];
        line.append("@@case p019 ");
        line.append("{\"v\":");
        json::format_bool(line, v);
        line.push('}');
        line.push('\n');
        write_stdout(line);
    }
    {
        let a0: i64 = 3;
        let a1: i64 = 4;
        let a2: i64 = 3;
        let v = solve_right_angle_triangle(a0, a1, a2);
        var line: u8[>..] = [];
        line.append("@@case p020 ");
        line.append("{\"v\":");
        json::format_bool(line, v);
        line.push('}');
        line.push('\n');
        write_stdout(line);
    }
    {
        let a0: i64 = 5;
        let a1: i64 = 5;
        let a2: i64 = 5;
        let v = solve_right_angle_triangle(a0, a1, a2);
        var line: u8[>..] = [];
        line.append("@@case p021 ");
        line.append("{\"v\":");
        json::format_bool(line, v);
        line.push('}');
        line.push('\n');
        write_stdout(line);
    }
    {
        let a0: i64 = 5;
        let a1: i64 = 6;
        let a2: i64 = 6;
        let v = solve_right_angle_triangle(a0, a1, a2);
        var line: u8[>..] = [];
        line.append("@@case p022 ");
        line.append("{\"v\":");
        json::format_bool(line, v);
        line.push('}');
        line.push('\n');
        write_stdout(line);
    }
    {
        let a0: i64 = 1;
        let a1: i64 = 1;
        let a2: i64 = 2;
        let v = solve_right_angle_triangle(a0, a1, a2);
        var line: u8[>..] = [];
        line.append("@@case p023 ");
        line.append("{\"v\":");
        json::format_bool(line, v);
        line.push('}');
        line.push('\n');
        write_stdout(line);
    }
    {
        let a0: i64 = 3;
        let a1: i64 = 4;
        let a2: i64 = 7;
        let v = solve_right_angle_triangle(a0, a1, a2);
        var line: u8[>..] = [];
        line.append("@@case p024 ");
        line.append("{\"v\":");
        json::format_bool(line, v);
        line.push('}');
        line.push('\n');
        write_stdout(line);
    }
    {
        let a0: i64 = 1;
        let a1: i64 = 2;
        let a2: i64 = 1;
        let v = solve_right_angle_triangle(a0, a1, a2);
        var line: u8[>..] = [];
        line.append("@@case p025 ");
        line.append("{\"v\":");
        json::format_bool(line, v);
        line.push('}');
        line.push('\n');
        write_stdout(line);
    }
    {
        let a0: i64 = 2;
        let a1: i64 = 1;
        let a2: i64 = 1;
        let v = solve_right_angle_triangle(a0, a1, a2);
        var line: u8[>..] = [];
        line.append("@@case p026 ");
        line.append("{\"v\":");
        json::format_bool(line, v);
        line.push('}');
        line.push('\n');
        write_stdout(line);
    }
    {
        let a0: i64 = 2;
        let a1: i64 = 2;
        let a2: i64 = 5;
        let v = solve_right_angle_triangle(a0, a1, a2);
        var line: u8[>..] = [];
        line.append("@@case p027 ");
        line.append("{\"v\":");
        json::format_bool(line, v);
        line.push('}');
        line.push('\n');
        write_stdout(line);
    }
    {
        let a0: i64 = 1;
        let a1: i64 = 8;
        let a2: i64 = 2;
        let v = solve_right_angle_triangle(a0, a1, a2);
        var line: u8[>..] = [];
        line.append("@@case p028 ");
        line.append("{\"v\":");
        json::format_bool(line, v);
        line.push('}');
        line.push('\n');
        write_stdout(line);
    }
    {
        let a0: i64 = 8;
        let a1: i64 = 8;
        let a2: i64 = 8;
        let v = solve_right_angle_triangle(a0, a1, a2);
        var line: u8[>..] = [];
        line.append("@@case p029 ");
        line.append("{\"v\":");
        json::format_bool(line, v);
        line.push('}');
        line.push('\n');
        write_stdout(line);
    }
    {
        let a0: i64 = 9;
        let a1: i64 = 12;
        let a2: i64 = 15;
        let v = solve_right_angle_triangle(a0, a1, a2);
        var line: u8[>..] = [];
        line.append("@@case p030 ");
        line.append("{\"v\":");
        json::format_bool(line, v);
        line.push('}');
        line.push('\n');
        write_stdout(line);
    }
    {
        let a0: i64 = 7;
        let a1: i64 = 9;
        let a2: i64 = 12;
        let v = solve_right_angle_triangle(a0, a1, a2);
        var line: u8[>..] = [];
        line.append("@@case p031 ");
        line.append("{\"v\":");
        json::format_bool(line, v);
        line.push('}');
        line.push('\n');
        write_stdout(line);
    }
    {
        let a0: i64 = 8;
        let a1: i64 = 15;
        let a2: i64 = 17;
        let v = solve_right_angle_triangle(a0, a1, a2);
        var line: u8[>..] = [];
        line.append("@@case p032 ");
        line.append("{\"v\":");
        json::format_bool(line, v);
        line.push('}');
        line.push('\n');
        write_stdout(line);
    }
    {
        let a0: i64 = 5;
        let a1: i64 = 13;
        let a2: i64 = 12;
        let v = solve_right_angle_triangle(a0, a1, a2);
        var line: u8[>..] = [];
        line.append("@@case p033 ");
        line.append("{\"v\":");
        json::format_bool(line, v);
        line.push('}');
        line.push('\n');
        write_stdout(line);
    }
    {
        let a0: i64 = 6;
        let a1: i64 = 8;
        let a2: i64 = 13;
        let v = solve_right_angle_triangle(a0, a1, a2);
        var line: u8[>..] = [];
        line.append("@@case p034 ");
        line.append("{\"v\":");
        json::format_bool(line, v);
        line.push('}');
        line.push('\n');
        write_stdout(line);
    }
    flush_stdout();
}
