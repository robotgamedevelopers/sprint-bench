// canary: sprint-corpus-9a92e7b2-f433-4ce1-9e5d-9f8f7900af58
const std = @import("std");

pub fn main() !void {
    const allocator = std.heap.page_allocator;
    var threaded = std.Io.Threaded.init(allocator, .{});
    defer threaded.deinit();
    const io = threaded.io();

    var input: std.ArrayList(u8) = .empty;
    defer input.deinit(allocator);
    var buf: [65536]u8 = undefined;
    while (true) {
        const n = std.Io.File.stdin().readStreaming(io, &.{buf[0..]}) catch |err| switch (err) {
            error.EndOfStream => break,
            else => return err,
        };
        try input.appendSlice(allocator, buf[0..n]);
    }
    // TODO: solve using input.items and print the answer with std.Io.File.stdout().writeStreamingAll(io, bytes)
}
