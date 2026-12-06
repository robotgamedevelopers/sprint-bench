// canary: sprint-corpus-d13e57f2-1920-47eb-9777-0fb501569295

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
    const actual = solution.@"certify_matching"(4, &[_]i64{ 0, 1, 1, 2, 2, 3 });
    var buffer: std.Io.Writer.Allocating = .init(std.heap.page_allocator);
    defer buffer.deinit();
    var out: std.json.Stringify = .{ .writer = &buffer.writer };
    encode0(&out, actual) catch return emit(io, "@@case p000 {\x22x\x22:\x22invalid result\x22}\x0a");
    try emit(io, "@@case p000 {\x22v\x22:");
    try emit(io, buffer.written());
    try emit(io, "}\n");
}

fn case1(io: std.Io) !void {
    const actual = solution.@"certify_matching"(4, &[_]i64{ 0, 1, 0, 2, 0, 3 });
    var buffer: std.Io.Writer.Allocating = .init(std.heap.page_allocator);
    defer buffer.deinit();
    var out: std.json.Stringify = .{ .writer = &buffer.writer };
    encode0(&out, actual) catch return emit(io, "@@case p001 {\x22x\x22:\x22invalid result\x22}\x0a");
    try emit(io, "@@case p001 {\x22v\x22:");
    try emit(io, buffer.written());
    try emit(io, "}\n");
}

fn case2(io: std.Io) !void {
    const actual = solution.@"certify_matching"(6, &[_]i64{ 0, 1, 1, 2, 0, 2, 0, 3, 0, 4, 0, 5 });
    var buffer: std.Io.Writer.Allocating = .init(std.heap.page_allocator);
    defer buffer.deinit();
    var out: std.json.Stringify = .{ .writer = &buffer.writer };
    encode0(&out, actual) catch return emit(io, "@@case p002 {\x22x\x22:\x22invalid result\x22}\x0a");
    try emit(io, "@@case p002 {\x22v\x22:");
    try emit(io, buffer.written());
    try emit(io, "}\n");
}

fn case3(io: std.Io) !void {
    const actual = solution.@"certify_matching"(1, &[_]i64{  });
    var buffer: std.Io.Writer.Allocating = .init(std.heap.page_allocator);
    defer buffer.deinit();
    var out: std.json.Stringify = .{ .writer = &buffer.writer };
    encode0(&out, actual) catch return emit(io, "@@case p003 {\x22x\x22:\x22invalid result\x22}\x0a");
    try emit(io, "@@case p003 {\x22v\x22:");
    try emit(io, buffer.written());
    try emit(io, "}\n");
}

pub fn main(init: std.process.Init) !void {

    try case0(init.io);

    try case1(init.io);

    try case2(init.io);

    try case3(init.io);

}
