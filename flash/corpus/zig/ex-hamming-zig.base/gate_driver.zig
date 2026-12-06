// canary: sprint-corpus-61529796-b8b0-4482-99a6-027ca063e702

const std = @import("std");

const solution = @import("solution.zig");

fn emit(io: std.Io, bytes: []const u8) !void {
    try std.Io.File.stdout().writeStreamingAll(io, bytes);
}

fn encode0(out: *std.json.Stringify, value: i64) anyerror!void {
    try out.write(value);
}

fn case0(io: std.Io) !void {
    const actual = solution.@"distance"("", "") catch return emit(io, "@@case p001 {\x22e\x22:1}\x0a");
    var buffer: std.Io.Writer.Allocating = .init(std.heap.page_allocator);
    defer buffer.deinit();
    var out: std.json.Stringify = .{ .writer = &buffer.writer };
    encode0(&out, actual) catch return emit(io, "@@case p001 {\x22x\x22:\x22invalid result\x22}\x0a");
    try emit(io, "@@case p001 {\x22v\x22:");
    try emit(io, buffer.written());
    try emit(io, "}\n");
}

fn case1(io: std.Io) !void {
    const actual = solution.@"distance"("A", "A") catch return emit(io, "@@case p002 {\x22e\x22:1}\x0a");
    var buffer: std.Io.Writer.Allocating = .init(std.heap.page_allocator);
    defer buffer.deinit();
    var out: std.json.Stringify = .{ .writer = &buffer.writer };
    encode0(&out, actual) catch return emit(io, "@@case p002 {\x22x\x22:\x22invalid result\x22}\x0a");
    try emit(io, "@@case p002 {\x22v\x22:");
    try emit(io, buffer.written());
    try emit(io, "}\n");
}

fn case2(io: std.Io) !void {
    const actual = solution.@"distance"("G", "T") catch return emit(io, "@@case p003 {\x22e\x22:1}\x0a");
    var buffer: std.Io.Writer.Allocating = .init(std.heap.page_allocator);
    defer buffer.deinit();
    var out: std.json.Stringify = .{ .writer = &buffer.writer };
    encode0(&out, actual) catch return emit(io, "@@case p003 {\x22x\x22:\x22invalid result\x22}\x0a");
    try emit(io, "@@case p003 {\x22v\x22:");
    try emit(io, buffer.written());
    try emit(io, "}\n");
}

fn case3(io: std.Io) !void {
    const actual = solution.@"distance"("GGACTGAAATCTG", "GGACTGAAATCTG") catch return emit(io, "@@case p004 {\x22e\x22:1}\x0a");
    var buffer: std.Io.Writer.Allocating = .init(std.heap.page_allocator);
    defer buffer.deinit();
    var out: std.json.Stringify = .{ .writer = &buffer.writer };
    encode0(&out, actual) catch return emit(io, "@@case p004 {\x22x\x22:\x22invalid result\x22}\x0a");
    try emit(io, "@@case p004 {\x22v\x22:");
    try emit(io, buffer.written());
    try emit(io, "}\n");
}

fn case4(io: std.Io) !void {
    const actual = solution.@"distance"("GGACGGATTCTG", "AGGACGGATTCT") catch return emit(io, "@@case p005 {\x22e\x22:1}\x0a");
    var buffer: std.Io.Writer.Allocating = .init(std.heap.page_allocator);
    defer buffer.deinit();
    var out: std.json.Stringify = .{ .writer = &buffer.writer };
    encode0(&out, actual) catch return emit(io, "@@case p005 {\x22x\x22:\x22invalid result\x22}\x0a");
    try emit(io, "@@case p005 {\x22v\x22:");
    try emit(io, buffer.written());
    try emit(io, "}\n");
}

fn case5(io: std.Io) !void {
    const actual = solution.@"distance"("AATG", "AAA") catch return emit(io, "@@case p006 {\x22e\x22:1}\x0a");
    var buffer: std.Io.Writer.Allocating = .init(std.heap.page_allocator);
    defer buffer.deinit();
    var out: std.json.Stringify = .{ .writer = &buffer.writer };
    encode0(&out, actual) catch return emit(io, "@@case p006 {\x22x\x22:\x22invalid result\x22}\x0a");
    try emit(io, "@@case p006 {\x22v\x22:");
    try emit(io, buffer.written());
    try emit(io, "}\n");
}

fn case6(io: std.Io) !void {
    const actual = solution.@"distance"("ATA", "AGTG") catch return emit(io, "@@case p007 {\x22e\x22:1}\x0a");
    var buffer: std.Io.Writer.Allocating = .init(std.heap.page_allocator);
    defer buffer.deinit();
    var out: std.json.Stringify = .{ .writer = &buffer.writer };
    encode0(&out, actual) catch return emit(io, "@@case p007 {\x22x\x22:\x22invalid result\x22}\x0a");
    try emit(io, "@@case p007 {\x22v\x22:");
    try emit(io, buffer.written());
    try emit(io, "}\n");
}

fn case7(io: std.Io) !void {
    const actual = solution.@"distance"("", "G") catch return emit(io, "@@case p008 {\x22e\x22:1}\x0a");
    var buffer: std.Io.Writer.Allocating = .init(std.heap.page_allocator);
    defer buffer.deinit();
    var out: std.json.Stringify = .{ .writer = &buffer.writer };
    encode0(&out, actual) catch return emit(io, "@@case p008 {\x22x\x22:\x22invalid result\x22}\x0a");
    try emit(io, "@@case p008 {\x22v\x22:");
    try emit(io, buffer.written());
    try emit(io, "}\n");
}

fn case8(io: std.Io) !void {
    const actual = solution.@"distance"("G", "") catch return emit(io, "@@case p009 {\x22e\x22:1}\x0a");
    var buffer: std.Io.Writer.Allocating = .init(std.heap.page_allocator);
    defer buffer.deinit();
    var out: std.json.Stringify = .{ .writer = &buffer.writer };
    encode0(&out, actual) catch return emit(io, "@@case p009 {\x22x\x22:\x22invalid result\x22}\x0a");
    try emit(io, "@@case p009 {\x22v\x22:");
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

}
