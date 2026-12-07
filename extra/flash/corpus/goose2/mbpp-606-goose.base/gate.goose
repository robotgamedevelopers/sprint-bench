// canary: sprint-corpus-ecc52fd4-454f-413c-9475-b142de90787a
import os;
import json;
import .solution;
fn card_write_float(out: u8[>..]&, v: f64) {
    assert(v >= -1.7976931348623157e308 && v <= 1.7976931348623157e308);
    json::format_number(out, v);
}
fn main() {
    {
        let a0: i64 = 90;
        let v = solve_radian_degree(a0);
        var line: u8[>..] = [];
        line.append("@@case p000 ");
        line.append("{\"v\":");
        card_write_float(line, v);
        line.push('}');
        line.push('\n');
        write_stdout(line);
    }
    {
        let a0: i64 = 60;
        let v = solve_radian_degree(a0);
        var line: u8[>..] = [];
        line.append("@@case p001 ");
        line.append("{\"v\":");
        card_write_float(line, v);
        line.push('}');
        line.push('\n');
        write_stdout(line);
    }
    {
        let a0: i64 = 120;
        let v = solve_radian_degree(a0);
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
        let v = solve_radian_degree(a0);
        var line: u8[>..] = [];
        line.append("@@case p003 ");
        line.append("{\"v\":");
        card_write_float(line, v);
        line.push('}');
        line.push('\n');
        write_stdout(line);
    }
    {
        let a0: i64 = 88;
        let v = solve_radian_degree(a0);
        var line: u8[>..] = [];
        line.append("@@case p004 ");
        line.append("{\"v\":");
        card_write_float(line, v);
        line.push('}');
        line.push('\n');
        write_stdout(line);
    }
    {
        let a0: i64 = 44;
        let v = solve_radian_degree(a0);
        var line: u8[>..] = [];
        line.append("@@case p005 ");
        line.append("{\"v\":");
        card_write_float(line, v);
        line.push('}');
        line.push('\n');
        write_stdout(line);
    }
    {
        let a0: i64 = -88;
        let v = solve_radian_degree(a0);
        var line: u8[>..] = [];
        line.append("@@case p006 ");
        line.append("{\"v\":");
        card_write_float(line, v);
        line.push('}');
        line.push('\n');
        write_stdout(line);
    }
    {
        let a0: i64 = 87;
        let v = solve_radian_degree(a0);
        var line: u8[>..] = [];
        line.append("@@case p007 ");
        line.append("{\"v\":");
        card_write_float(line, v);
        line.push('}');
        line.push('\n');
        write_stdout(line);
    }
    {
        let a0: i64 = 32;
        let v = solve_radian_degree(a0);
        var line: u8[>..] = [];
        line.append("@@case p008 ");
        line.append("{\"v\":");
        card_write_float(line, v);
        line.push('}');
        line.push('\n');
        write_stdout(line);
    }
    {
        let a0: i64 = -261;
        let v = solve_radian_degree(a0);
        var line: u8[>..] = [];
        line.append("@@case p009 ");
        line.append("{\"v\":");
        card_write_float(line, v);
        line.push('}');
        line.push('\n');
        write_stdout(line);
    }
    {
        let a0: i64 = 31;
        let v = solve_radian_degree(a0);
        var line: u8[>..] = [];
        line.append("@@case p010 ");
        line.append("{\"v\":");
        card_write_float(line, v);
        line.push('}');
        line.push('\n');
        write_stdout(line);
    }
    {
        let a0: i64 = 86;
        let v = solve_radian_degree(a0);
        var line: u8[>..] = [];
        line.append("@@case p011 ");
        line.append("{\"v\":");
        card_write_float(line, v);
        line.push('}');
        line.push('\n');
        write_stdout(line);
    }
    {
        let a0: i64 = 89;
        let v = solve_radian_degree(a0);
        var line: u8[>..] = [];
        line.append("@@case p012 ");
        line.append("{\"v\":");
        card_write_float(line, v);
        line.push('}');
        line.push('\n');
        write_stdout(line);
    }
    {
        let a0: i64 = 85;
        let v = solve_radian_degree(a0);
        var line: u8[>..] = [];
        line.append("@@case p013 ");
        line.append("{\"v\":");
        card_write_float(line, v);
        line.push('}');
        line.push('\n');
        write_stdout(line);
    }
    {
        let a0: i64 = 43;
        let v = solve_radian_degree(a0);
        var line: u8[>..] = [];
        line.append("@@case p014 ");
        line.append("{\"v\":");
        card_write_float(line, v);
        line.push('}');
        line.push('\n');
        write_stdout(line);
    }
    {
        let a0: i64 = 18;
        let v = solve_radian_degree(a0);
        var line: u8[>..] = [];
        line.append("@@case p015 ");
        line.append("{\"v\":");
        card_write_float(line, v);
        line.push('}');
        line.push('\n');
        write_stdout(line);
    }
    {
        let a0: i64 = -82;
        let v = solve_radian_degree(a0);
        var line: u8[>..] = [];
        line.append("@@case p016 ");
        line.append("{\"v\":");
        card_write_float(line, v);
        line.push('}');
        line.push('\n');
        write_stdout(line);
    }
    {
        let a0: i64 = 29;
        let v = solve_radian_degree(a0);
        var line: u8[>..] = [];
        line.append("@@case p017 ");
        line.append("{\"v\":");
        card_write_float(line, v);
        line.push('}');
        line.push('\n');
        write_stdout(line);
    }
    {
        let a0: i64 = 42;
        let v = solve_radian_degree(a0);
        var line: u8[>..] = [];
        line.append("@@case p018 ");
        line.append("{\"v\":");
        card_write_float(line, v);
        line.push('}');
        line.push('\n');
        write_stdout(line);
    }
    {
        let a0: i64 = 9;
        let v = solve_radian_degree(a0);
        var line: u8[>..] = [];
        line.append("@@case p019 ");
        line.append("{\"v\":");
        card_write_float(line, v);
        line.push('}');
        line.push('\n');
        write_stdout(line);
    }
    {
        let a0: i64 = 28;
        let v = solve_radian_degree(a0);
        var line: u8[>..] = [];
        line.append("@@case p020 ");
        line.append("{\"v\":");
        card_write_float(line, v);
        line.push('}');
        line.push('\n');
        write_stdout(line);
    }
    {
        let a0: i64 = 63;
        let v = solve_radian_degree(a0);
        var line: u8[>..] = [];
        line.append("@@case p021 ");
        line.append("{\"v\":");
        card_write_float(line, v);
        line.push('}');
        line.push('\n');
        write_stdout(line);
    }
    {
        let a0: i64 = 91;
        let v = solve_radian_degree(a0);
        var line: u8[>..] = [];
        line.append("@@case p022 ");
        line.append("{\"v\":");
        card_write_float(line, v);
        line.push('}');
        line.push('\n');
        write_stdout(line);
    }
    {
        let a0: i64 = 62;
        let v = solve_radian_degree(a0);
        var line: u8[>..] = [];
        line.append("@@case p023 ");
        line.append("{\"v\":");
        card_write_float(line, v);
        line.push('}');
        line.push('\n');
        write_stdout(line);
    }
    {
        let a0: i64 = -270;
        let v = solve_radian_degree(a0);
        var line: u8[>..] = [];
        line.append("@@case p024 ");
        line.append("{\"v\":");
        card_write_float(line, v);
        line.push('}');
        line.push('\n');
        write_stdout(line);
    }
    {
        let a0: i64 = -92;
        let v = solve_radian_degree(a0);
        var line: u8[>..] = [];
        line.append("@@case p025 ");
        line.append("{\"v\":");
        card_write_float(line, v);
        line.push('}');
        line.push('\n');
        write_stdout(line);
    }
    {
        let a0: i64 = -179;
        let v = solve_radian_degree(a0);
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
