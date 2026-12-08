// canary: sprint-corpus-1b809ca9-4a16-4c7e-9128-d7f57788a413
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
