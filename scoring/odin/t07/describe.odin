// Reads one array shape, or lists every element of array_shapes, out of the
// emitted declarations of one unit. The
// build compiles it once per unit, with that unit's emitted file in ../unit.
package main

import "core:fmt"
import "core:os"
import arrays "../unit"

Found :: struct {
	count: int,
	min:   u32,
	max:   u32,
	fixed: bool,
}

look :: proc(table, field: string) -> (f: Found) {
	for s in arrays.array_shapes {
		if s.table == table && s.field == field {
			f.count += 1
			f.min = s.min
			f.max = s.max
			f.fixed = s.fixed
		}
	}
	return
}

main :: proc() {
	if len(os.args) == 1 {
		// Every element of array_shapes, one line each, in its order.
		for s in arrays.array_shapes {
			fmt.printf("S\t%s\t%s\t%d\t%d\t%v\n", s.table, s.field, s.min, s.max, s.fixed)
		}
		return
	}
	if len(os.args) != 3 {
		os.exit(2)
	}
	f := look(os.args[1], os.args[2])
	switch f.count {
	case 0:
		fmt.println(`{"ok":false,"reason":"not_an_array"}`)
	case 1:
		// The braces ride as arguments: Odin's format string reads `{` itself.
		fmt.printf("%s%d%s%d%s%v%s\n", `{"ok":true,"value":{"min":`, f.min, `,"max":`, f.max, `,"fixed":`, f.fixed, `}}`)
	case:
		fmt.println(`{"ok":false,"reason":"duplicate_entry"}`)
	}
}
