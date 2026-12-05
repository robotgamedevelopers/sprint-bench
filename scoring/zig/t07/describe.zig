// Reads one array shape out of the emitted declarations of a unit, or lists
// every declaration the unit's emitted file holds.
const std = @import("std");

const units = struct {
    pub const t07pilot = @import("t07pilot.zig");
    pub const t07shape = @import("t07shape.zig");
};

extern "c" fn printf([*:0]const u8, ...) c_int;

fn shape(comptime Unit: type, table: []const u8, field: []const u8) bool {
    inline for (comptime std.meta.declarations(Unit)) |t| {
        if (std.mem.eql(u8, t, table)) {
            const Table = @field(Unit, t);
            inline for (comptime std.meta.declarations(Table)) |f| {
                if (std.mem.eql(u8, f, field)) {
                    const Field = @field(Table, f);
                    const min: u32 = Field.min;
                    const max: u32 = Field.max;
                    const fixed: bool = Field.fixed;
                    const word: [*:0]const u8 = if (fixed) "true" else "false";
                    _ = printf("{\"ok\":true,\"value\":{\"min\":%u,\"max\":%u,\"fixed\":%s}}\n", @as(c_uint, min), @as(c_uint, max), word);
                    return true;
                }
            }
        }
    }
    return false;
}

fn isType(comptime T: type, comptime name: []const u8) bool {
    return @TypeOf(@field(T, name)) == type;
}

fn isShape(comptime T: type, comptime name: []const u8) bool {
    if (!isType(T, name)) return false;
    const F = @field(T, name);
    return @hasDecl(F, "min") and @hasDecl(F, "max") and @hasDecl(F, "fixed");
}

// A field struct declares exactly `min: u32`, `max: u32` and `fixed: bool`: anything else in
// it, or one of the three with another type, is reported as an "X" line.
fn extraInShape(comptime Field: type, comptime t: [:0]const u8, comptime f: [:0]const u8) void {
    inline for (comptime std.meta.declarations(Field)) |leaf| {
        const known = comptime std.mem.eql(u8, leaf, "min") or std.mem.eql(u8, leaf, "max") or std.mem.eql(u8, leaf, "fixed");
        if (comptime !known) _ = printf("X\t%s.%s.%s\n", t.ptr, f.ptr, leaf.ptr);
    }
    if (comptime @TypeOf(Field.min) != u32) _ = printf("X\t%s.%s.min:type\n", t.ptr, f.ptr);
    if (comptime @TypeOf(Field.max) != u32) _ = printf("X\t%s.%s.max:type\n", t.ptr, f.ptr);
    if (comptime @TypeOf(Field.fixed) != bool) _ = printf("X\t%s.%s.fixed:type\n", t.ptr, f.ptr);
}

// One line per declaration: "T <table>" for a table struct, "F <table> <field> <min> <max> <fixed>"
// for an array struct inside it, "X <name>" for anything else.
fn list(comptime Unit: type) void {
    inline for (comptime std.meta.declarations(Unit)) |t| {
        if (comptime !isType(Unit, t)) {
            _ = printf("X\t%s\n", t.ptr);
        } else {
            const Table = @field(Unit, t);
            _ = printf("T\t%s\n", t.ptr);
            inline for (comptime std.meta.declarations(Table)) |f| {
                if (comptime isShape(Table, f)) {
                    const Field = @field(Table, f);
                    const min: u32 = Field.min;
                    const max: u32 = Field.max;
                    const fixed: bool = Field.fixed;
                    const word: [*:0]const u8 = if (fixed) "true" else "false";
                    _ = printf("F\t%s\t%s\t%u\t%u\t%s\n", t.ptr, f.ptr, @as(c_uint, min), @as(c_uint, max), word);
                    extraInShape(Field, t, f);
                } else {
                    _ = printf("X\t%s.%s\n", t.ptr, f.ptr);
                }
            }
        }
    }
}

pub export fn main(argc: c_int, argv: [*][*:0]u8) c_int {
    if (argc == 2) {
        const unit = std.mem.span(argv[1]);
        inline for (comptime std.meta.declarations(units)) |u| {
            if (std.mem.eql(u8, u, unit)) list(@field(units, u));
        }
        return 0;
    }
    if (argc != 4) return 2;
    const unit = std.mem.span(argv[1]);
    const table = std.mem.span(argv[2]);
    const field = std.mem.span(argv[3]);
    var found = false;
    inline for (comptime std.meta.declarations(units)) |u| {
        if (std.mem.eql(u8, u, unit)) found = shape(@field(units, u), table, field);
    }
    if (!found) _ = printf("{\"ok\":false,\"reason\":\"not_an_array\"}\n");
    return 0;
}
