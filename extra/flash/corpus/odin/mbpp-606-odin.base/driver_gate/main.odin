#+feature dynamic-literals
// canary: sprint-corpus-de9dfe1d-8dfc-4401-930e-e4f76d6ca9cc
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
    call_radian_degree: proc(i64) -> f64 = p.radian_degree
    emit("p000", call_radian_degree(i64(90)))
    emit("p001", call_radian_degree(i64(60)))
    emit("p002", call_radian_degree(i64(120)))
    emit("p003", call_radian_degree(i64(0)))
    emit("p004", call_radian_degree(i64(88)))
    emit("p005", call_radian_degree(i64(44)))
    emit("p006", call_radian_degree(i64(-88)))
    emit("p007", call_radian_degree(i64(87)))
    emit("p008", call_radian_degree(i64(32)))
    emit("p009", call_radian_degree(i64(-261)))
    emit("p010", call_radian_degree(i64(31)))
    emit("p011", call_radian_degree(i64(86)))
    emit("p012", call_radian_degree(i64(89)))
    emit("p013", call_radian_degree(i64(85)))
    emit("p014", call_radian_degree(i64(43)))
    emit("p015", call_radian_degree(i64(18)))
    emit("p016", call_radian_degree(i64(-82)))
    emit("p017", call_radian_degree(i64(29)))
    emit("p018", call_radian_degree(i64(42)))
    emit("p019", call_radian_degree(i64(9)))
    emit("p020", call_radian_degree(i64(28)))
    emit("p021", call_radian_degree(i64(63)))
    emit("p022", call_radian_degree(i64(91)))
    emit("p023", call_radian_degree(i64(62)))
    emit("p024", call_radian_degree(i64(-270)))
    emit("p025", call_radian_degree(i64(-92)))
    emit("p026", call_radian_degree(i64(-179)))
}
