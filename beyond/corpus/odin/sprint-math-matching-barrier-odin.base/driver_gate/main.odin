#+feature dynamic-literals
// canary: sprint-corpus-25d99382-9da5-4b56-991f-47b3ea06b167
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
    call_certify_matching: proc(i64, []i64) -> []i64 = p.certify_matching
    emit("p000", call_certify_matching(i64(4), []i64{i64(0), i64(1), i64(1), i64(2), i64(2), i64(3)}))
    emit("p001", call_certify_matching(i64(4), []i64{i64(0), i64(1), i64(0), i64(2), i64(0), i64(3)}))
    emit("p002", call_certify_matching(i64(6), []i64{i64(0), i64(1), i64(1), i64(2), i64(0), i64(2), i64(0), i64(3), i64(0), i64(4), i64(0), i64(5)}))
    emit("p003", call_certify_matching(i64(1), []i64{}))
}
