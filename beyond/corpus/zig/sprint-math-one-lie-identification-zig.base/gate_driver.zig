// canary: sprint-corpus-42351a67-9002-4043-9677-3a9204308f4e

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
    const actual = solution.@"certify_identification"(2, 3, &[_]i64{ 2 }, &[_]i64{ 1 });
    var buffer: std.Io.Writer.Allocating = .init(std.heap.page_allocator);
    defer buffer.deinit();
    var out: std.json.Stringify = .{ .writer = &buffer.writer };
    encode0(&out, actual) catch return emit(io, "@@case p-majority {\x22x\x22:\x22invalid result\x22}\x0a");
    try emit(io, "@@case p-majority {\x22v\x22:");
    try emit(io, buffer.written());
    try emit(io, "}\n");
}

fn case1(io: std.Io) !void {
    const actual = solution.@"certify_identification"(2, 2, &[_]i64{ 2 }, &[_]i64{ 1 });
    var buffer: std.Io.Writer.Allocating = .init(std.heap.page_allocator);
    defer buffer.deinit();
    var out: std.json.Stringify = .{ .writer = &buffer.writer };
    encode0(&out, actual) catch return emit(io, "@@case p-two-reports {\x22x\x22:\x22invalid result\x22}\x0a");
    try emit(io, "@@case p-two-reports {\x22v\x22:");
    try emit(io, buffer.written());
    try emit(io, "}\n");
}

fn case2(io: std.Io) !void {
    const actual = solution.@"certify_identification"(3, 0, &[_]i64{ 2, 4 }, &[_]i64{ 0, 3 });
    var buffer: std.Io.Writer.Allocating = .init(std.heap.page_allocator);
    defer buffer.deinit();
    var out: std.json.Stringify = .{ .writer = &buffer.writer };
    encode0(&out, actual) catch return emit(io, "@@case p-disabled {\x22x\x22:\x22invalid result\x22}\x0a");
    try emit(io, "@@case p-disabled {\x22v\x22:");
    try emit(io, buffer.written());
    try emit(io, "}\n");
}

pub fn main(init: std.process.Init) !void {

    try case0(init.io);

    try case1(init.io);

    try case2(init.io);

}
