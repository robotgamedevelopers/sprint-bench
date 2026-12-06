#+feature dynamic-literals
// canary: sprint-corpus-fb2b0d7a-6b05-4349-9ca7-3023347c1431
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
    call_certify_identification: proc(i64, i64, []i64, []i64) -> []i64 = p.certify_identification
    emit("p-majority", call_certify_identification(i64(2), i64(3), []i64{i64(2)}, []i64{i64(1)}))
    emit("p-two-reports", call_certify_identification(i64(2), i64(2), []i64{i64(2)}, []i64{i64(1)}))
    emit("p-disabled", call_certify_identification(i64(3), i64(0), []i64{i64(2), i64(4)}, []i64{i64(0), i64(3)}))
}
