#+feature dynamic-literals
// canary: sprint-corpus-d7c49bcd-55c5-40e0-95bd-35c9a8f1717e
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
    call_circle_circumference: proc(i64) -> f64 = p.circle_circumference
    emit("p000", call_circle_circumference(i64(10)))
    emit("p001", call_circle_circumference(i64(5)))
    emit("p002", call_circle_circumference(i64(4)))
    emit("p003", call_circle_circumference(i64(82)))
    emit("p004", call_circle_circumference(i64(41)))
    emit("p005", call_circle_circumference(i64(87)))
    emit("p006", call_circle_circumference(i64(29)))
    emit("p007", call_circle_circumference(i64(58)))
    emit("p008", call_circle_circumference(i64(70)))
    emit("p009", call_circle_circumference(i64(3)))
    emit("p010", call_circle_circumference(i64(51)))
    emit("p011", call_circle_circumference(i64(50)))
    emit("p012", call_circle_circumference(i64(49)))
    emit("p013", call_circle_circumference(i64(52)))
    emit("p014", call_circle_circumference(i64(78)))
    emit("p015", call_circle_circumference(i64(15)))
    emit("p016", call_circle_circumference(i64(14)))
    emit("p017", call_circle_circumference(i64(53)))
    emit("p018", call_circle_circumference(i64(76)))
    emit("p019", call_circle_circumference(i64(80)))
    emit("p020", call_circle_circumference(i64(83)))
    emit("p021", call_circle_circumference(i64(43)))
    emit("p022", call_circle_circumference(i64(13)))
    emit("p023", call_circle_circumference(i64(85)))
    emit("p024", call_circle_circumference(i64(47)))
    emit("p025", call_circle_circumference(i64(84)))
    emit("p026", call_circle_circumference(i64(45)))
}
