// canary: sprint-corpus-a2d5b4b1-9719-4c32-9869-2d91002fe89a
const std = @import("std");

// Zig 0.17 reads standard input through std.Io:
var threaded_io: ?std.Io = null;
fn io() std.Io {
    if (threaded_io == null) {
        var th = std.Io.Threaded.init(std.heap.page_allocator, .{});
        threaded_io = th.io();
    }
    return threaded_io.?;
}

pub fn main() !void {
    var buf: [65536]u8 = undefined;
    const n = std.Io.File.stdin().readStreaming(io(), &.{buf[0..]}) catch 0;
    _ = n;
    // TODO: read all of standard input (loop until 0), solve, and write with std.Io.File.stdout().writeStreamingAll(io(), bytes)
}
