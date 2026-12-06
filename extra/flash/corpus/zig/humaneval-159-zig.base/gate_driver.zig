// canary: sprint-corpus-349cc4ec-e9be-487f-942d-3a85759e14f9

const std = @import("std");

const solution = @import("solution.zig");

fn emit(io: std.Io, bytes: []const u8) !void {
    try std.Io.File.stdout().writeStreamingAll(io, bytes);
}

fn encode1(out: *std.json.Stringify, value: i64) anyerror!void {
    try out.write(value);
}

fn encode0(out: *std.json.Stringify, value: []const i64) anyerror!void {
    try out.beginArray();
    for (value) |v| try encode1(out, v);
    try out.endArray();
}

fn case0(io: std.Io) !void {
    const actual = solution.@"eat"(5, 6, 10);
    var buffer: std.Io.Writer.Allocating = .init(std.heap.page_allocator);
    defer buffer.deinit();
    var out: std.json.Stringify = .{ .writer = &buffer.writer };
    encode0(&out, actual) catch return emit(io, "@@case p000 {\x22x\x22:\x22invalid result\x22}\x0a");
    try emit(io, "@@case p000 {\x22v\x22:");
    try emit(io, buffer.written());
    try emit(io, "}\n");
}

fn case1(io: std.Io) !void {
    const actual = solution.@"eat"(4, 8, 9);
    var buffer: std.Io.Writer.Allocating = .init(std.heap.page_allocator);
    defer buffer.deinit();
    var out: std.json.Stringify = .{ .writer = &buffer.writer };
    encode0(&out, actual) catch return emit(io, "@@case p001 {\x22x\x22:\x22invalid result\x22}\x0a");
    try emit(io, "@@case p001 {\x22v\x22:");
    try emit(io, buffer.written());
    try emit(io, "}\n");
}

fn case2(io: std.Io) !void {
    const actual = solution.@"eat"(1, 10, 10);
    var buffer: std.Io.Writer.Allocating = .init(std.heap.page_allocator);
    defer buffer.deinit();
    var out: std.json.Stringify = .{ .writer = &buffer.writer };
    encode0(&out, actual) catch return emit(io, "@@case p002 {\x22x\x22:\x22invalid result\x22}\x0a");
    try emit(io, "@@case p002 {\x22v\x22:");
    try emit(io, buffer.written());
    try emit(io, "}\n");
}

fn case3(io: std.Io) !void {
    const actual = solution.@"eat"(2, 11, 5);
    var buffer: std.Io.Writer.Allocating = .init(std.heap.page_allocator);
    defer buffer.deinit();
    var out: std.json.Stringify = .{ .writer = &buffer.writer };
    encode0(&out, actual) catch return emit(io, "@@case p003 {\x22x\x22:\x22invalid result\x22}\x0a");
    try emit(io, "@@case p003 {\x22v\x22:");
    try emit(io, buffer.written());
    try emit(io, "}\n");
}

fn case4(io: std.Io) !void {
    const actual = solution.@"eat"(4, 5, 7);
    var buffer: std.Io.Writer.Allocating = .init(std.heap.page_allocator);
    defer buffer.deinit();
    var out: std.json.Stringify = .{ .writer = &buffer.writer };
    encode0(&out, actual) catch return emit(io, "@@case p004 {\x22x\x22:\x22invalid result\x22}\x0a");
    try emit(io, "@@case p004 {\x22v\x22:");
    try emit(io, buffer.written());
    try emit(io, "}\n");
}

fn case5(io: std.Io) !void {
    const actual = solution.@"eat"(4, 5, 1);
    var buffer: std.Io.Writer.Allocating = .init(std.heap.page_allocator);
    defer buffer.deinit();
    var out: std.json.Stringify = .{ .writer = &buffer.writer };
    encode0(&out, actual) catch return emit(io, "@@case p005 {\x22x\x22:\x22invalid result\x22}\x0a");
    try emit(io, "@@case p005 {\x22v\x22:");
    try emit(io, buffer.written());
    try emit(io, "}\n");
}

fn case6(io: std.Io) !void {
    const actual = solution.@"eat"(0, 0, 0);
    var buffer: std.Io.Writer.Allocating = .init(std.heap.page_allocator);
    defer buffer.deinit();
    var out: std.json.Stringify = .{ .writer = &buffer.writer };
    encode0(&out, actual) catch return emit(io, "@@case p006 {\x22x\x22:\x22invalid result\x22}\x0a");
    try emit(io, "@@case p006 {\x22v\x22:");
    try emit(io, buffer.written());
    try emit(io, "}\n");
}

fn case7(io: std.Io) !void {
    const actual = solution.@"eat"(5, 0, 5);
    var buffer: std.Io.Writer.Allocating = .init(std.heap.page_allocator);
    defer buffer.deinit();
    var out: std.json.Stringify = .{ .writer = &buffer.writer };
    encode0(&out, actual) catch return emit(io, "@@case p007 {\x22x\x22:\x22invalid result\x22}\x0a");
    try emit(io, "@@case p007 {\x22v\x22:");
    try emit(io, buffer.written());
    try emit(io, "}\n");
}

fn case8(io: std.Io) !void {
    const actual = solution.@"eat"(2, 2, 2);
    var buffer: std.Io.Writer.Allocating = .init(std.heap.page_allocator);
    defer buffer.deinit();
    var out: std.json.Stringify = .{ .writer = &buffer.writer };
    encode0(&out, actual) catch return emit(io, "@@case p008 {\x22x\x22:\x22invalid result\x22}\x0a");
    try emit(io, "@@case p008 {\x22v\x22:");
    try emit(io, buffer.written());
    try emit(io, "}\n");
}

fn case9(io: std.Io) !void {
    const actual = solution.@"eat"(0, 0, 5);
    var buffer: std.Io.Writer.Allocating = .init(std.heap.page_allocator);
    defer buffer.deinit();
    var out: std.json.Stringify = .{ .writer = &buffer.writer };
    encode0(&out, actual) catch return emit(io, "@@case p009 {\x22x\x22:\x22invalid result\x22}\x0a");
    try emit(io, "@@case p009 {\x22v\x22:");
    try emit(io, buffer.written());
    try emit(io, "}\n");
}

fn case10(io: std.Io) !void {
    const actual = solution.@"eat"(0, 0, 1);
    var buffer: std.Io.Writer.Allocating = .init(std.heap.page_allocator);
    defer buffer.deinit();
    var out: std.json.Stringify = .{ .writer = &buffer.writer };
    encode0(&out, actual) catch return emit(io, "@@case p010 {\x22x\x22:\x22invalid result\x22}\x0a");
    try emit(io, "@@case p010 {\x22v\x22:");
    try emit(io, buffer.written());
    try emit(io, "}\n");
}

fn case11(io: std.Io) !void {
    const actual = solution.@"eat"(1, 0, 1);
    var buffer: std.Io.Writer.Allocating = .init(std.heap.page_allocator);
    defer buffer.deinit();
    var out: std.json.Stringify = .{ .writer = &buffer.writer };
    encode0(&out, actual) catch return emit(io, "@@case p011 {\x22x\x22:\x22invalid result\x22}\x0a");
    try emit(io, "@@case p011 {\x22v\x22:");
    try emit(io, buffer.written());
    try emit(io, "}\n");
}

fn case12(io: std.Io) !void {
    const actual = solution.@"eat"(6, 0, 6);
    var buffer: std.Io.Writer.Allocating = .init(std.heap.page_allocator);
    defer buffer.deinit();
    var out: std.json.Stringify = .{ .writer = &buffer.writer };
    encode0(&out, actual) catch return emit(io, "@@case p012 {\x22x\x22:\x22invalid result\x22}\x0a");
    try emit(io, "@@case p012 {\x22v\x22:");
    try emit(io, buffer.written());
    try emit(io, "}\n");
}

fn case13(io: std.Io) !void {
    const actual = solution.@"eat"(0, 4, 0);
    var buffer: std.Io.Writer.Allocating = .init(std.heap.page_allocator);
    defer buffer.deinit();
    var out: std.json.Stringify = .{ .writer = &buffer.writer };
    encode0(&out, actual) catch return emit(io, "@@case p013 {\x22x\x22:\x22invalid result\x22}\x0a");
    try emit(io, "@@case p013 {\x22v\x22:");
    try emit(io, buffer.written());
    try emit(io, "}\n");
}

fn case14(io: std.Io) !void {
    const actual = solution.@"eat"(0, 5, 1);
    var buffer: std.Io.Writer.Allocating = .init(std.heap.page_allocator);
    defer buffer.deinit();
    var out: std.json.Stringify = .{ .writer = &buffer.writer };
    encode0(&out, actual) catch return emit(io, "@@case p014 {\x22x\x22:\x22invalid result\x22}\x0a");
    try emit(io, "@@case p014 {\x22v\x22:");
    try emit(io, buffer.written());
    try emit(io, "}\n");
}

fn case15(io: std.Io) !void {
    const actual = solution.@"eat"(3, 9, 4);
    var buffer: std.Io.Writer.Allocating = .init(std.heap.page_allocator);
    defer buffer.deinit();
    var out: std.json.Stringify = .{ .writer = &buffer.writer };
    encode0(&out, actual) catch return emit(io, "@@case p015 {\x22x\x22:\x22invalid result\x22}\x0a");
    try emit(io, "@@case p015 {\x22v\x22:");
    try emit(io, buffer.written());
    try emit(io, "}\n");
}

fn case16(io: std.Io) !void {
    const actual = solution.@"eat"(4, 5, 5);
    var buffer: std.Io.Writer.Allocating = .init(std.heap.page_allocator);
    defer buffer.deinit();
    var out: std.json.Stringify = .{ .writer = &buffer.writer };
    encode0(&out, actual) catch return emit(io, "@@case p016 {\x22x\x22:\x22invalid result\x22}\x0a");
    try emit(io, "@@case p016 {\x22v\x22:");
    try emit(io, buffer.written());
    try emit(io, "}\n");
}

fn case17(io: std.Io) !void {
    const actual = solution.@"eat"(0, 1, 1);
    var buffer: std.Io.Writer.Allocating = .init(std.heap.page_allocator);
    defer buffer.deinit();
    var out: std.json.Stringify = .{ .writer = &buffer.writer };
    encode0(&out, actual) catch return emit(io, "@@case p017 {\x22x\x22:\x22invalid result\x22}\x0a");
    try emit(io, "@@case p017 {\x22v\x22:");
    try emit(io, buffer.written());
    try emit(io, "}\n");
}

fn case18(io: std.Io) !void {
    const actual = solution.@"eat"(9, 0, 7);
    var buffer: std.Io.Writer.Allocating = .init(std.heap.page_allocator);
    defer buffer.deinit();
    var out: std.json.Stringify = .{ .writer = &buffer.writer };
    encode0(&out, actual) catch return emit(io, "@@case p018 {\x22x\x22:\x22invalid result\x22}\x0a");
    try emit(io, "@@case p018 {\x22v\x22:");
    try emit(io, buffer.written());
    try emit(io, "}\n");
}

fn case19(io: std.Io) !void {
    const actual = solution.@"eat"(1, 9, 0);
    var buffer: std.Io.Writer.Allocating = .init(std.heap.page_allocator);
    defer buffer.deinit();
    var out: std.json.Stringify = .{ .writer = &buffer.writer };
    encode0(&out, actual) catch return emit(io, "@@case p019 {\x22x\x22:\x22invalid result\x22}\x0a");
    try emit(io, "@@case p019 {\x22v\x22:");
    try emit(io, buffer.written());
    try emit(io, "}\n");
}

fn case20(io: std.Io) !void {
    const actual = solution.@"eat"(0, 6, 7);
    var buffer: std.Io.Writer.Allocating = .init(std.heap.page_allocator);
    defer buffer.deinit();
    var out: std.json.Stringify = .{ .writer = &buffer.writer };
    encode0(&out, actual) catch return emit(io, "@@case p020 {\x22x\x22:\x22invalid result\x22}\x0a");
    try emit(io, "@@case p020 {\x22v\x22:");
    try emit(io, buffer.written());
    try emit(io, "}\n");
}

fn case21(io: std.Io) !void {
    const actual = solution.@"eat"(0, 7, 7);
    var buffer: std.Io.Writer.Allocating = .init(std.heap.page_allocator);
    defer buffer.deinit();
    var out: std.json.Stringify = .{ .writer = &buffer.writer };
    encode0(&out, actual) catch return emit(io, "@@case p021 {\x22x\x22:\x22invalid result\x22}\x0a");
    try emit(io, "@@case p021 {\x22v\x22:");
    try emit(io, buffer.written());
    try emit(io, "}\n");
}

fn case22(io: std.Io) !void {
    const actual = solution.@"eat"(0, 5, 5);
    var buffer: std.Io.Writer.Allocating = .init(std.heap.page_allocator);
    defer buffer.deinit();
    var out: std.json.Stringify = .{ .writer = &buffer.writer };
    encode0(&out, actual) catch return emit(io, "@@case p022 {\x22x\x22:\x22invalid result\x22}\x0a");
    try emit(io, "@@case p022 {\x22v\x22:");
    try emit(io, buffer.written());
    try emit(io, "}\n");
}

fn case23(io: std.Io) !void {
    const actual = solution.@"eat"(6, 1, 7);
    var buffer: std.Io.Writer.Allocating = .init(std.heap.page_allocator);
    defer buffer.deinit();
    var out: std.json.Stringify = .{ .writer = &buffer.writer };
    encode0(&out, actual) catch return emit(io, "@@case p023 {\x22x\x22:\x22invalid result\x22}\x0a");
    try emit(io, "@@case p023 {\x22v\x22:");
    try emit(io, buffer.written());
    try emit(io, "}\n");
}

fn case24(io: std.Io) !void {
    const actual = solution.@"eat"(2, 3, 1);
    var buffer: std.Io.Writer.Allocating = .init(std.heap.page_allocator);
    defer buffer.deinit();
    var out: std.json.Stringify = .{ .writer = &buffer.writer };
    encode0(&out, actual) catch return emit(io, "@@case p024 {\x22x\x22:\x22invalid result\x22}\x0a");
    try emit(io, "@@case p024 {\x22v\x22:");
    try emit(io, buffer.written());
    try emit(io, "}\n");
}

fn case25(io: std.Io) !void {
    const actual = solution.@"eat"(0, 10, 5);
    var buffer: std.Io.Writer.Allocating = .init(std.heap.page_allocator);
    defer buffer.deinit();
    var out: std.json.Stringify = .{ .writer = &buffer.writer };
    encode0(&out, actual) catch return emit(io, "@@case p025 {\x22x\x22:\x22invalid result\x22}\x0a");
    try emit(io, "@@case p025 {\x22v\x22:");
    try emit(io, buffer.written());
    try emit(io, "}\n");
}

fn case26(io: std.Io) !void {
    const actual = solution.@"eat"(1, 10, 5);
    var buffer: std.Io.Writer.Allocating = .init(std.heap.page_allocator);
    defer buffer.deinit();
    var out: std.json.Stringify = .{ .writer = &buffer.writer };
    encode0(&out, actual) catch return emit(io, "@@case p026 {\x22x\x22:\x22invalid result\x22}\x0a");
    try emit(io, "@@case p026 {\x22v\x22:");
    try emit(io, buffer.written());
    try emit(io, "}\n");
}

fn case27(io: std.Io) !void {
    const actual = solution.@"eat"(5, 6, 6);
    var buffer: std.Io.Writer.Allocating = .init(std.heap.page_allocator);
    defer buffer.deinit();
    var out: std.json.Stringify = .{ .writer = &buffer.writer };
    encode0(&out, actual) catch return emit(io, "@@case p027 {\x22x\x22:\x22invalid result\x22}\x0a");
    try emit(io, "@@case p027 {\x22v\x22:");
    try emit(io, buffer.written());
    try emit(io, "}\n");
}

fn case28(io: std.Io) !void {
    const actual = solution.@"eat"(5, 5, 5);
    var buffer: std.Io.Writer.Allocating = .init(std.heap.page_allocator);
    defer buffer.deinit();
    var out: std.json.Stringify = .{ .writer = &buffer.writer };
    encode0(&out, actual) catch return emit(io, "@@case p028 {\x22x\x22:\x22invalid result\x22}\x0a");
    try emit(io, "@@case p028 {\x22v\x22:");
    try emit(io, buffer.written());
    try emit(io, "}\n");
}

fn case29(io: std.Io) !void {
    const actual = solution.@"eat"(7, 7, 6);
    var buffer: std.Io.Writer.Allocating = .init(std.heap.page_allocator);
    defer buffer.deinit();
    var out: std.json.Stringify = .{ .writer = &buffer.writer };
    encode0(&out, actual) catch return emit(io, "@@case p029 {\x22x\x22:\x22invalid result\x22}\x0a");
    try emit(io, "@@case p029 {\x22v\x22:");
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

    try case27(init.io);

    try case28(init.io);

    try case29(init.io);

}
