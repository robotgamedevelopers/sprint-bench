#+feature dynamic-literals
// canary: sprint-corpus-9c3b102b-05a5-47e9-963a-dc33a5430697
package main

import p "../solution"
import "core:encoding/json"
import "core:fmt"

emit :: proc(id: string, value: any) {
    raw, err := json.marshal(value, {sort_maps_by_key = true})
    if err != nil {
        fmt.printfln("@@case %s %s", id, `{"x":"value cannot be represented as JSON"}`)
        return
    }
    defer delete(raw)
    fmt.printfln("@@case %s %s%s%s", id, `{"v":`, string(raw), "}")
}

main :: proc() {
    call_cyclic_fibers: proc(i64, []i64) -> string = p.cyclic_fibers
    emit("one", call_cyclic_fibers(i64(2), []i64{i64(1), i64(1), i64(1), i64(0)}))
    emit("several", call_cyclic_fibers(i64(1), []i64{i64(3), i64(2)}))
    emit("inconsistent", call_cyclic_fibers(i64(2), []i64{i64(1), i64(1), i64(0), i64(2)}))
}
