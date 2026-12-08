// canary: sprint-corpus-1b809ca9-4a16-4c7e-9128-d7f57788a413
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
