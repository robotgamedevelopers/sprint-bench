// canary: sprint-corpus-9c991567-525e-4087-9f3f-929639768208

const std = @import("std");

const solution = @import("solution.zig");

fn emit(io: std.Io, bytes: []const u8) !void {
    try std.Io.File.stdout().writeStreamingAll(io, bytes);
}

fn encode0(out: *std.json.Stringify, value: []const u8) anyerror!void {
    if (!std.unicode.utf8ValidateSlice(value)) return error.InvalidUtf8;
    try out.write(value);
}

fn case0(io: std.Io) !void {
    const actual = solution.@"cyclic_fibers"(2, &[_]i64{ 1, 1, 1, 0 });
    var buffer: std.Io.Writer.Allocating = .init(std.heap.page_allocator);
    defer buffer.deinit();
    var out: std.json.Stringify = .{ .writer = &buffer.writer };
    encode0(&out, actual) catch return emit(io, "@@case one {\x22x\x22:\x22invalid result\x22}\x0a");
    try emit(io, "@@case one {\x22v\x22:");
    try emit(io, buffer.written());
    try emit(io, "}\n");
}

fn case1(io: std.Io) !void {
    const actual = solution.@"cyclic_fibers"(1, &[_]i64{ 3, 2 });
    var buffer: std.Io.Writer.Allocating = .init(std.heap.page_allocator);
    defer buffer.deinit();
    var out: std.json.Stringify = .{ .writer = &buffer.writer };
    encode0(&out, actual) catch return emit(io, "@@case several {\x22x\x22:\x22invalid result\x22}\x0a");
    try emit(io, "@@case several {\x22v\x22:");
    try emit(io, buffer.written());
    try emit(io, "}\n");
}

fn case2(io: std.Io) !void {
    const actual = solution.@"cyclic_fibers"(2, &[_]i64{ 1, 1, 0, 2 });
    var buffer: std.Io.Writer.Allocating = .init(std.heap.page_allocator);
    defer buffer.deinit();
    var out: std.json.Stringify = .{ .writer = &buffer.writer };
    encode0(&out, actual) catch return emit(io, "@@case inconsistent {\x22x\x22:\x22invalid result\x22}\x0a");
    try emit(io, "@@case inconsistent {\x22v\x22:");
    try emit(io, buffer.written());
    try emit(io, "}\n");
}

pub fn main(init: std.process.Init) !void {

    try case0(init.io);

    try case1(init.io);

    try case2(init.io);

}
