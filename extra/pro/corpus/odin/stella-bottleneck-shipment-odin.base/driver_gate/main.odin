#+feature dynamic-literals
// canary: sprint-corpus-3016ee6e-f32a-4cb8-9a3f-84f07374739b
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
    call_dispatch: proc([]i64) -> []i64 = p.dispatch
    emit("p000", call_dispatch([]i64{i64(1), i64(1), i64(2), i64(2), i64(0), i64(2), i64(0), i64(2), i64(0), i64(0), i64(2), i64(7), i64(0), i64(0), i64(2), i64(7)}))
    emit("p001", call_dispatch([]i64{i64(1), i64(1), i64(0), i64(1), i64(0), i64(1), i64(0), i64(1)}))
    emit("p002", call_dispatch([]i64{i64(2), i64(2), i64(3), i64(2), i64(1), i64(2), i64(1), i64(2), i64(1), i64(2), i64(1), i64(2), i64(0), i64(0), i64(1), i64(1), i64(1), i64(0), i64(1), i64(2), i64(0), i64(1), i64(1), i64(5)}))
}
