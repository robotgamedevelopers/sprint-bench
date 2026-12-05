// canary: sprint-corpus-b413255d-ad65-4837-9105-bb2f6b9ab960

const std = @import("std");

const solution = @import("solution.zig");

fn emit(io: std.Io, bytes: []const u8) !void {
    try std.Io.File.stdout().writeStreamingAll(io, bytes);
}

fn encode0(out: *std.json.Stringify, value: f64) anyerror!void {
    if (!std.math.isFinite(value)) return error.NonFinite;
    try out.print("{e}", .{value});
}

fn case0(io: std.Io) !void {
    const actual = solution.@"radian_degree"(90);
    var buffer: std.Io.Writer.Allocating = .init(std.heap.page_allocator);
    defer buffer.deinit();
    var out: std.json.Stringify = .{ .writer = &buffer.writer };
    encode0(&out, actual) catch return emit(io, "@@case p000 {\x22x\x22:\x22invalid result\x22}\x0a");
    try emit(io, "@@case p000 {\x22v\x22:");
    try emit(io, buffer.written());
    try emit(io, "}\n");
}

fn case1(io: std.Io) !void {
    const actual = solution.@"radian_degree"(60);
    var buffer: std.Io.Writer.Allocating = .init(std.heap.page_allocator);
    defer buffer.deinit();
    var out: std.json.Stringify = .{ .writer = &buffer.writer };
    encode0(&out, actual) catch return emit(io, "@@case p001 {\x22x\x22:\x22invalid result\x22}\x0a");
    try emit(io, "@@case p001 {\x22v\x22:");
    try emit(io, buffer.written());
    try emit(io, "}\n");
}

fn case2(io: std.Io) !void {
    const actual = solution.@"radian_degree"(120);
    var buffer: std.Io.Writer.Allocating = .init(std.heap.page_allocator);
    defer buffer.deinit();
    var out: std.json.Stringify = .{ .writer = &buffer.writer };
    encode0(&out, actual) catch return emit(io, "@@case p002 {\x22x\x22:\x22invalid result\x22}\x0a");
    try emit(io, "@@case p002 {\x22v\x22:");
    try emit(io, buffer.written());
    try emit(io, "}\n");
}

fn case3(io: std.Io) !void {
    const actual = solution.@"radian_degree"(0);
    var buffer: std.Io.Writer.Allocating = .init(std.heap.page_allocator);
    defer buffer.deinit();
    var out: std.json.Stringify = .{ .writer = &buffer.writer };
    encode0(&out, actual) catch return emit(io, "@@case p003 {\x22x\x22:\x22invalid result\x22}\x0a");
    try emit(io, "@@case p003 {\x22v\x22:");
    try emit(io, buffer.written());
    try emit(io, "}\n");
}

fn case4(io: std.Io) !void {
    const actual = solution.@"radian_degree"(88);
    var buffer: std.Io.Writer.Allocating = .init(std.heap.page_allocator);
    defer buffer.deinit();
    var out: std.json.Stringify = .{ .writer = &buffer.writer };
    encode0(&out, actual) catch return emit(io, "@@case p004 {\x22x\x22:\x22invalid result\x22}\x0a");
    try emit(io, "@@case p004 {\x22v\x22:");
    try emit(io, buffer.written());
    try emit(io, "}\n");
}

fn case5(io: std.Io) !void {
    const actual = solution.@"radian_degree"(44);
    var buffer: std.Io.Writer.Allocating = .init(std.heap.page_allocator);
    defer buffer.deinit();
    var out: std.json.Stringify = .{ .writer = &buffer.writer };
    encode0(&out, actual) catch return emit(io, "@@case p005 {\x22x\x22:\x22invalid result\x22}\x0a");
    try emit(io, "@@case p005 {\x22v\x22:");
    try emit(io, buffer.written());
    try emit(io, "}\n");
}

fn case6(io: std.Io) !void {
    const actual = solution.@"radian_degree"(-88);
    var buffer: std.Io.Writer.Allocating = .init(std.heap.page_allocator);
    defer buffer.deinit();
    var out: std.json.Stringify = .{ .writer = &buffer.writer };
    encode0(&out, actual) catch return emit(io, "@@case p006 {\x22x\x22:\x22invalid result\x22}\x0a");
    try emit(io, "@@case p006 {\x22v\x22:");
    try emit(io, buffer.written());
    try emit(io, "}\n");
}

fn case7(io: std.Io) !void {
    const actual = solution.@"radian_degree"(87);
    var buffer: std.Io.Writer.Allocating = .init(std.heap.page_allocator);
    defer buffer.deinit();
    var out: std.json.Stringify = .{ .writer = &buffer.writer };
    encode0(&out, actual) catch return emit(io, "@@case p007 {\x22x\x22:\x22invalid result\x22}\x0a");
    try emit(io, "@@case p007 {\x22v\x22:");
    try emit(io, buffer.written());
    try emit(io, "}\n");
}

fn case8(io: std.Io) !void {
    const actual = solution.@"radian_degree"(32);
    var buffer: std.Io.Writer.Allocating = .init(std.heap.page_allocator);
    defer buffer.deinit();
    var out: std.json.Stringify = .{ .writer = &buffer.writer };
    encode0(&out, actual) catch return emit(io, "@@case p008 {\x22x\x22:\x22invalid result\x22}\x0a");
    try emit(io, "@@case p008 {\x22v\x22:");
    try emit(io, buffer.written());
    try emit(io, "}\n");
}

fn case9(io: std.Io) !void {
    const actual = solution.@"radian_degree"(-261);
    var buffer: std.Io.Writer.Allocating = .init(std.heap.page_allocator);
    defer buffer.deinit();
    var out: std.json.Stringify = .{ .writer = &buffer.writer };
    encode0(&out, actual) catch return emit(io, "@@case p009 {\x22x\x22:\x22invalid result\x22}\x0a");
    try emit(io, "@@case p009 {\x22v\x22:");
    try emit(io, buffer.written());
    try emit(io, "}\n");
}

fn case10(io: std.Io) !void {
    const actual = solution.@"radian_degree"(31);
    var buffer: std.Io.Writer.Allocating = .init(std.heap.page_allocator);
    defer buffer.deinit();
    var out: std.json.Stringify = .{ .writer = &buffer.writer };
    encode0(&out, actual) catch return emit(io, "@@case p010 {\x22x\x22:\x22invalid result\x22}\x0a");
    try emit(io, "@@case p010 {\x22v\x22:");
    try emit(io, buffer.written());
    try emit(io, "}\n");
}

fn case11(io: std.Io) !void {
    const actual = solution.@"radian_degree"(86);
    var buffer: std.Io.Writer.Allocating = .init(std.heap.page_allocator);
    defer buffer.deinit();
    var out: std.json.Stringify = .{ .writer = &buffer.writer };
    encode0(&out, actual) catch return emit(io, "@@case p011 {\x22x\x22:\x22invalid result\x22}\x0a");
    try emit(io, "@@case p011 {\x22v\x22:");
    try emit(io, buffer.written());
    try emit(io, "}\n");
}

fn case12(io: std.Io) !void {
    const actual = solution.@"radian_degree"(89);
    var buffer: std.Io.Writer.Allocating = .init(std.heap.page_allocator);
    defer buffer.deinit();
    var out: std.json.Stringify = .{ .writer = &buffer.writer };
    encode0(&out, actual) catch return emit(io, "@@case p012 {\x22x\x22:\x22invalid result\x22}\x0a");
    try emit(io, "@@case p012 {\x22v\x22:");
    try emit(io, buffer.written());
    try emit(io, "}\n");
}

fn case13(io: std.Io) !void {
    const actual = solution.@"radian_degree"(85);
    var buffer: std.Io.Writer.Allocating = .init(std.heap.page_allocator);
    defer buffer.deinit();
    var out: std.json.Stringify = .{ .writer = &buffer.writer };
    encode0(&out, actual) catch return emit(io, "@@case p013 {\x22x\x22:\x22invalid result\x22}\x0a");
    try emit(io, "@@case p013 {\x22v\x22:");
    try emit(io, buffer.written());
    try emit(io, "}\n");
}

fn case14(io: std.Io) !void {
    const actual = solution.@"radian_degree"(43);
    var buffer: std.Io.Writer.Allocating = .init(std.heap.page_allocator);
    defer buffer.deinit();
    var out: std.json.Stringify = .{ .writer = &buffer.writer };
    encode0(&out, actual) catch return emit(io, "@@case p014 {\x22x\x22:\x22invalid result\x22}\x0a");
    try emit(io, "@@case p014 {\x22v\x22:");
    try emit(io, buffer.written());
    try emit(io, "}\n");
}

fn case15(io: std.Io) !void {
    const actual = solution.@"radian_degree"(18);
    var buffer: std.Io.Writer.Allocating = .init(std.heap.page_allocator);
    defer buffer.deinit();
    var out: std.json.Stringify = .{ .writer = &buffer.writer };
    encode0(&out, actual) catch return emit(io, "@@case p015 {\x22x\x22:\x22invalid result\x22}\x0a");
    try emit(io, "@@case p015 {\x22v\x22:");
    try emit(io, buffer.written());
    try emit(io, "}\n");
}

fn case16(io: std.Io) !void {
    const actual = solution.@"radian_degree"(-82);
    var buffer: std.Io.Writer.Allocating = .init(std.heap.page_allocator);
    defer buffer.deinit();
    var out: std.json.Stringify = .{ .writer = &buffer.writer };
    encode0(&out, actual) catch return emit(io, "@@case p016 {\x22x\x22:\x22invalid result\x22}\x0a");
    try emit(io, "@@case p016 {\x22v\x22:");
    try emit(io, buffer.written());
    try emit(io, "}\n");
}

fn case17(io: std.Io) !void {
    const actual = solution.@"radian_degree"(29);
    var buffer: std.Io.Writer.Allocating = .init(std.heap.page_allocator);
    defer buffer.deinit();
    var out: std.json.Stringify = .{ .writer = &buffer.writer };
    encode0(&out, actual) catch return emit(io, "@@case p017 {\x22x\x22:\x22invalid result\x22}\x0a");
    try emit(io, "@@case p017 {\x22v\x22:");
    try emit(io, buffer.written());
    try emit(io, "}\n");
}

fn case18(io: std.Io) !void {
    const actual = solution.@"radian_degree"(42);
    var buffer: std.Io.Writer.Allocating = .init(std.heap.page_allocator);
    defer buffer.deinit();
    var out: std.json.Stringify = .{ .writer = &buffer.writer };
    encode0(&out, actual) catch return emit(io, "@@case p018 {\x22x\x22:\x22invalid result\x22}\x0a");
    try emit(io, "@@case p018 {\x22v\x22:");
    try emit(io, buffer.written());
    try emit(io, "}\n");
}

fn case19(io: std.Io) !void {
    const actual = solution.@"radian_degree"(9);
    var buffer: std.Io.Writer.Allocating = .init(std.heap.page_allocator);
    defer buffer.deinit();
    var out: std.json.Stringify = .{ .writer = &buffer.writer };
    encode0(&out, actual) catch return emit(io, "@@case p019 {\x22x\x22:\x22invalid result\x22}\x0a");
    try emit(io, "@@case p019 {\x22v\x22:");
    try emit(io, buffer.written());
    try emit(io, "}\n");
}

fn case20(io: std.Io) !void {
    const actual = solution.@"radian_degree"(28);
    var buffer: std.Io.Writer.Allocating = .init(std.heap.page_allocator);
    defer buffer.deinit();
    var out: std.json.Stringify = .{ .writer = &buffer.writer };
    encode0(&out, actual) catch return emit(io, "@@case p020 {\x22x\x22:\x22invalid result\x22}\x0a");
    try emit(io, "@@case p020 {\x22v\x22:");
    try emit(io, buffer.written());
    try emit(io, "}\n");
}

fn case21(io: std.Io) !void {
    const actual = solution.@"radian_degree"(63);
    var buffer: std.Io.Writer.Allocating = .init(std.heap.page_allocator);
    defer buffer.deinit();
    var out: std.json.Stringify = .{ .writer = &buffer.writer };
    encode0(&out, actual) catch return emit(io, "@@case p021 {\x22x\x22:\x22invalid result\x22}\x0a");
    try emit(io, "@@case p021 {\x22v\x22:");
    try emit(io, buffer.written());
    try emit(io, "}\n");
}

fn case22(io: std.Io) !void {
    const actual = solution.@"radian_degree"(91);
    var buffer: std.Io.Writer.Allocating = .init(std.heap.page_allocator);
    defer buffer.deinit();
    var out: std.json.Stringify = .{ .writer = &buffer.writer };
    encode0(&out, actual) catch return emit(io, "@@case p022 {\x22x\x22:\x22invalid result\x22}\x0a");
    try emit(io, "@@case p022 {\x22v\x22:");
    try emit(io, buffer.written());
    try emit(io, "}\n");
}

fn case23(io: std.Io) !void {
    const actual = solution.@"radian_degree"(62);
    var buffer: std.Io.Writer.Allocating = .init(std.heap.page_allocator);
    defer buffer.deinit();
    var out: std.json.Stringify = .{ .writer = &buffer.writer };
    encode0(&out, actual) catch return emit(io, "@@case p023 {\x22x\x22:\x22invalid result\x22}\x0a");
    try emit(io, "@@case p023 {\x22v\x22:");
    try emit(io, buffer.written());
    try emit(io, "}\n");
}

fn case24(io: std.Io) !void {
    const actual = solution.@"radian_degree"(-270);
    var buffer: std.Io.Writer.Allocating = .init(std.heap.page_allocator);
    defer buffer.deinit();
    var out: std.json.Stringify = .{ .writer = &buffer.writer };
    encode0(&out, actual) catch return emit(io, "@@case p024 {\x22x\x22:\x22invalid result\x22}\x0a");
    try emit(io, "@@case p024 {\x22v\x22:");
    try emit(io, buffer.written());
    try emit(io, "}\n");
}

fn case25(io: std.Io) !void {
    const actual = solution.@"radian_degree"(-92);
    var buffer: std.Io.Writer.Allocating = .init(std.heap.page_allocator);
    defer buffer.deinit();
    var out: std.json.Stringify = .{ .writer = &buffer.writer };
    encode0(&out, actual) catch return emit(io, "@@case p025 {\x22x\x22:\x22invalid result\x22}\x0a");
    try emit(io, "@@case p025 {\x22v\x22:");
    try emit(io, buffer.written());
    try emit(io, "}\n");
}

fn case26(io: std.Io) !void {
    const actual = solution.@"radian_degree"(-179);
    var buffer: std.Io.Writer.Allocating = .init(std.heap.page_allocator);
    defer buffer.deinit();
    var out: std.json.Stringify = .{ .writer = &buffer.writer };
    encode0(&out, actual) catch return emit(io, "@@case p026 {\x22x\x22:\x22invalid result\x22}\x0a");
    try emit(io, "@@case p026 {\x22v\x22:");
    try emit(io, buffer.written());
    try emit(io, "}\n");
}

pub fn main(init: std.process.Init) !void {

    try case0(init.io);

    try case1(init.io);

    try case2(init.io);

    try case3(init.io);

    try case4(init.io);

    try case5(init.io);

    try case6(init.io);

    try case7(init.io);

    try case8(init.io);

    try case9(init.io);

    try case10(init.io);

    try case11(init.io);

    try case12(init.io);

    try case13(init.io);

    try case14(init.io);

    try case15(init.io);

    try case16(init.io);

    try case17(init.io);

    try case18(init.io);

    try case19(init.io);

    try case20(init.io);

    try case21(init.io);

    try case22(init.io);

    try case23(init.io);

    try case24(init.io);

    try case25(init.io);

    try case26(init.io);

}
