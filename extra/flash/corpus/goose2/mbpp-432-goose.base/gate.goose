// canary: sprint-corpus-e97a88b9-8a31-4f7c-9f79-51e9d7b8dc6b
import os;
import json;
import .solution;
fn card_write_float(out: u8[>..]&, v: f64) {
    assert(v >= -1.7976931348623157e308 && v <= 1.7976931348623157e308);
    json::format_number(out, v);
}
fn main() {
    {
        let a0: i64 = 15;
        let a1: i64 = 25;
        let a2: i64 = 35;
        let v = solve_median_trapezium(a0, a1, a2);
        var line: u8[>..] = [];
        line.append("@@case p000 ");
        line.append("{\"v\":");
        card_write_float(line, v);
        line.push('}');
        line.push('\n');
        write_stdout(line);
    }
    {
        let a0: i64 = 10;
        let a1: i64 = 20;
        let a2: i64 = 30;
        let v = solve_median_trapezium(a0, a1, a2);
        var line: u8[>..] = [];
        line.append("@@case p001 ");
        line.append("{\"v\":");
        card_write_float(line, v);
        line.push('}');
        line.push('\n');
        write_stdout(line);
    }
    {
        let a0: i64 = 6;
        let a1: i64 = 9;
        let a2: i64 = 4;
        let v = solve_median_trapezium(a0, a1, a2);
        var line: u8[>..] = [];
        line.append("@@case p002 ");
        line.append("{\"v\":");
        card_write_float(line, v);
        line.push('}');
        line.push('\n');
        write_stdout(line);
    }
    {
        let a0: i64 = 0;
        let a1: i64 = 0;
        let a2: i64 = 0;
        let v = solve_median_trapezium(a0, a1, a2);
        var line: u8[>..] = [];
        line.append("@@case p003 ");
        line.append("{\"v\":");
        card_write_float(line, v);
        line.push('}');
        line.push('\n');
        write_stdout(line);
    }
    {
        let a0: i64 = -88;
        let a1: i64 = 0;
        let a2: i64 = 0;
        let v = solve_median_trapezium(a0, a1, a2);
        var line: u8[>..] = [];
        line.append("@@case p004 ");
        line.append("{\"v\":");
        card_write_float(line, v);
        line.push('}');
        line.push('\n');
        write_stdout(line);
    }
    {
        let a0: i64 = -88;
        let a1: i64 = 0;
        let a2: i64 = -88;
        let v = solve_median_trapezium(a0, a1, a2);
        var line: u8[>..] = [];
        line.append("@@case p005 ");
        line.append("{\"v\":");
        card_write_float(line, v);
        line.push('}');
        line.push('\n');
        write_stdout(line);
    }
    {
        let a0: i64 = 1;
        let a1: i64 = 0;
        let a2: i64 = 1000000;
        let v = solve_median_trapezium(a0, a1, a2);
        var line: u8[>..] = [];
        line.append("@@case p006 ");
        line.append("{\"v\":");
        card_write_float(line, v);
        line.push('}');
        line.push('\n');
        write_stdout(line);
    }
    {
        let a0: i64 = 0;
        let a1: i64 = 999999;
        let a2: i64 = 1000000;
        let v = solve_median_trapezium(a0, a1, a2);
        var line: u8[>..] = [];
        line.append("@@case p007 ");
        line.append("{\"v\":");
        card_write_float(line, v);
        line.push('}');
        line.push('\n');
        write_stdout(line);
    }
    {
        let a0: i64 = 0;
        let a1: i64 = 1000000;
        let a2: i64 = 999998;
        let v = solve_median_trapezium(a0, a1, a2);
        var line: u8[>..] = [];
        line.append("@@case p008 ");
        line.append("{\"v\":");
        card_write_float(line, v);
        line.push('}');
        line.push('\n');
        write_stdout(line);
    }
    {
        let a0: i64 = 1000001;
        let a1: i64 = 0;
        let a2: i64 = 1000000;
        let v = solve_median_trapezium(a0, a1, a2);
        var line: u8[>..] = [];
        line.append("@@case p009 ");
        line.append("{\"v\":");
        card_write_float(line, v);
        line.push('}');
        line.push('\n');
        write_stdout(line);
    }
    {
        let a0: i64 = 1000000;
        let a1: i64 = 0;
        let a2: i64 = 1000000;
        let v = solve_median_trapezium(a0, a1, a2);
        var line: u8[>..] = [];
        line.append("@@case p010 ");
        line.append("{\"v\":");
        card_write_float(line, v);
        line.push('}');
        line.push('\n');
        write_stdout(line);
    }
    {
        let a0: i64 = 1000001;
        let a1: i64 = 1000000;
        let a2: i64 = 0;
        let v = solve_median_trapezium(a0, a1, a2);
        var line: u8[>..] = [];
        line.append("@@case p011 ");
        line.append("{\"v\":");
        card_write_float(line, v);
        line.push('}');
        line.push('\n');
        write_stdout(line);
    }
    {
        let a0: i64 = 0;
        let a1: i64 = 10000001;
        let a2: i64 = 1000000;
        let v = solve_median_trapezium(a0, a1, a2);
        var line: u8[>..] = [];
        line.append("@@case p012 ");
        line.append("{\"v\":");
        card_write_float(line, v);
        line.push('}');
        line.push('\n');
        write_stdout(line);
    }
    {
        let a0: i64 = -88;
        let a1: i64 = 999999;
        let a2: i64 = 10000001;
        let v = solve_median_trapezium(a0, a1, a2);
        var line: u8[>..] = [];
        line.append("@@case p013 ");
        line.append("{\"v\":");
        card_write_float(line, v);
        line.push('}');
        line.push('\n');
        write_stdout(line);
    }
    {
        let a0: i64 = 10000000;
        let a1: i64 = 1000001;
        let a2: i64 = 1;
        let v = solve_median_trapezium(a0, a1, a2);
        var line: u8[>..] = [];
        line.append("@@case p014 ");
        line.append("{\"v\":");
        card_write_float(line, v);
        line.push('}');
        line.push('\n');
        write_stdout(line);
    }
    {
        let a0: i64 = -88;
        let a1: i64 = 1000000;
        let a2: i64 = 1000000;
        let v = solve_median_trapezium(a0, a1, a2);
        var line: u8[>..] = [];
        line.append("@@case p015 ");
        line.append("{\"v\":");
        card_write_float(line, v);
        line.push('}');
        line.push('\n');
        write_stdout(line);
    }
    {
        let a0: i64 = 0;
        let a1: i64 = 10000002;
        let a2: i64 = 10000002;
        let v = solve_median_trapezium(a0, a1, a2);
        var line: u8[>..] = [];
        line.append("@@case p016 ");
        line.append("{\"v\":");
        card_write_float(line, v);
        line.push('}');
        line.push('\n');
        write_stdout(line);
    }
    {
        let a0: i64 = 9999999;
        let a1: i64 = 10000001;
        let a2: i64 = 0;
        let v = solve_median_trapezium(a0, a1, a2);
        var line: u8[>..] = [];
        line.append("@@case p017 ");
        line.append("{\"v\":");
        card_write_float(line, v);
        line.push('}');
        line.push('\n');
        write_stdout(line);
    }
    {
        let a0: i64 = 0;
        let a1: i64 = 10000001;
        let a2: i64 = 10000001;
        let v = solve_median_trapezium(a0, a1, a2);
        var line: u8[>..] = [];
        line.append("@@case p018 ");
        line.append("{\"v\":");
        card_write_float(line, v);
        line.push('}');
        line.push('\n');
        write_stdout(line);
    }
    {
        let a0: i64 = 999997;
        let a1: i64 = 999998;
        let a2: i64 = 999997;
        let v = solve_median_trapezium(a0, a1, a2);
        var line: u8[>..] = [];
        line.append("@@case p019 ");
        line.append("{\"v\":");
        card_write_float(line, v);
        line.push('}');
        line.push('\n');
        write_stdout(line);
    }
    {
        let a0: i64 = 1000001;
        let a1: i64 = 999997;
        let a2: i64 = 999998;
        let v = solve_median_trapezium(a0, a1, a2);
        var line: u8[>..] = [];
        line.append("@@case p020 ");
        line.append("{\"v\":");
        card_write_float(line, v);
        line.push('}');
        line.push('\n');
        write_stdout(line);
    }
    {
        let a0: i64 = -88;
        let a1: i64 = 10000000;
        let a2: i64 = 1000000;
        let v = solve_median_trapezium(a0, a1, a2);
        var line: u8[>..] = [];
        line.append("@@case p021 ");
        line.append("{\"v\":");
        card_write_float(line, v);
        line.push('}');
        line.push('\n');
        write_stdout(line);
    }
    {
        let a0: i64 = 999999;
        let a1: i64 = 1000000;
        let a2: i64 = 1000000;
        let v = solve_median_trapezium(a0, a1, a2);
        var line: u8[>..] = [];
        line.append("@@case p022 ");
        line.append("{\"v\":");
        card_write_float(line, v);
        line.push('}');
        line.push('\n');
        write_stdout(line);
    }
    {
        let a0: i64 = 1000000;
        let a1: i64 = 999999;
        let a2: i64 = 1000000;
        let v = solve_median_trapezium(a0, a1, a2);
        var line: u8[>..] = [];
        line.append("@@case p023 ");
        line.append("{\"v\":");
        card_write_float(line, v);
        line.push('}');
        line.push('\n');
        write_stdout(line);
    }
    {
        let a0: i64 = 999997;
        let a1: i64 = 1000001;
        let a2: i64 = 1000001;
        let v = solve_median_trapezium(a0, a1, a2);
        var line: u8[>..] = [];
        line.append("@@case p024 ");
        line.append("{\"v\":");
        card_write_float(line, v);
        line.push('}');
        line.push('\n');
        write_stdout(line);
    }
    {
        let a0: i64 = 999997;
        let a1: i64 = 999998;
        let a2: i64 = 10000000;
        let v = solve_median_trapezium(a0, a1, a2);
        var line: u8[>..] = [];
        line.append("@@case p025 ");
        line.append("{\"v\":");
        card_write_float(line, v);
        line.push('}');
        line.push('\n');
        write_stdout(line);
    }
    {
        let a0: i64 = 999999;
        let a1: i64 = 1000000;
        let a2: i64 = 10000001;
        let v = solve_median_trapezium(a0, a1, a2);
        var line: u8[>..] = [];
        line.append("@@case p026 ");
        line.append("{\"v\":");
        card_write_float(line, v);
        line.push('}');
        line.push('\n');
        write_stdout(line);
    }
    flush_stdout();
}
