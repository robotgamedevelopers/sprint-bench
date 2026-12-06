#+feature dynamic-literals
// canary: sprint-corpus-27ec1846-23e9-479b-9f5d-e395483b79b3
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
    call_allocate_cubicles: proc([]i64) -> []i64 = p.allocate_cubicles
    emit("p001", call_allocate_cubicles([]i64{i64(65), i64(1), i64(56)}))
    emit("p002", call_allocate_cubicles([]i64{i64(5), i64(6), i64(18), i64(56), i64(18), i64(8), i64(1)}))
    emit("p003", call_allocate_cubicles([]i64{}))
    emit("p004", call_allocate_cubicles([]i64{i64(5)}))
    emit("p005", call_allocate_cubicles([]i64{i64(3), i64(3), i64(3), i64(3), i64(3)}))
    emit("p006", call_allocate_cubicles([]i64{i64(3), i64(1)}))
    emit("p007", call_allocate_cubicles([]i64{i64(5), i64(5), i64(6), i64(18), i64(56), i64(18), i64(8), i64(1), i64(1)}))
    emit("p008", call_allocate_cubicles([]i64{i64(5), i64(6), i64(18), i64(56), i64(18), i64(8), i64(1)}))
    emit("p009", call_allocate_cubicles([]i64{i64(52), i64(7), i64(26), i64(29), i64(54), i64(17), i64(22), i64(29), i64(29), i64(36), i64(2), i64(31), i64(44), i64(25), i64(47), i64(30), i64(44), i64(47), i64(59), i64(30)}))
    emit("p010", call_allocate_cubicles([]i64{i64(38), i64(21), i64(19), i64(2), i64(25), i64(62), i64(40), i64(50), i64(12), i64(8), i64(33), i64(47), i64(5), i64(37), i64(59), i64(30), i64(60), i64(4), i64(35), i64(63), i64(7), i64(53), i64(13), i64(24), i64(16), i64(6), i64(10), i64(11), i64(20), i64(18), i64(43), i64(46), i64(32), i64(9), i64(26), i64(36), i64(28), i64(44), i64(65), i64(45), i64(56), i64(15), i64(58), i64(49), i64(51), i64(3), i64(22), i64(39), i64(31), i64(52)}))
    emit("p011", call_allocate_cubicles([]i64{i64(5), i64(17), i64(23), i64(3), i64(18), i64(43), i64(59), i64(62), i64(13), i64(48), i64(54), i64(40), i64(21), i64(18), i64(2), i64(7), i64(21), i64(35), i64(13), i64(27), i64(42), i64(21), i64(38), i64(13), i64(60), i64(13), i64(65), i64(52), i64(38), i64(14), i64(59), i64(63), i64(51), i64(4), i64(31), i64(13), i64(19), i64(42), i64(27), i64(65), i64(1), i64(34), i64(32), i64(46), i64(13), i64(4), i64(29), i64(46), i64(11), i64(56)}))
    emit("p012", call_allocate_cubicles([]i64{i64(21), i64(12), i64(54), i64(50), i64(51), i64(4), i64(9), i64(7), i64(4), i64(11), i64(33), i64(35), i64(42), i64(56), i64(4), i64(43), i64(42), i64(33), i64(64), i64(55), i64(55), i64(3), i64(5), i64(8), i64(53), i64(44), i64(3), i64(2), i64(49), i64(1), i64(23), i64(65), i64(29), i64(33), i64(47), i64(57), i64(65), i64(57), i64(22), i64(48), i64(30), i64(42), i64(64), i64(55), i64(3), i64(14), i64(55), i64(41), i64(60), i64(45), i64(56), i64(58), i64(13), i64(33), i64(39), i64(1), i64(42), i64(40), i64(44), i64(36), i64(28), i64(47), i64(6), i64(52), i64(65), i64(8), i64(17), i64(47), i64(54), i64(54), i64(4), i64(24), i64(41), i64(1), i64(23), i64(37), i64(65), i64(13), i64(30), i64(26), i64(48), i64(29), i64(28), i64(34), i64(55), i64(62), i64(58), i64(52), i64(28), i64(12), i64(15), i64(10), i64(45), i64(29), i64(19), i64(46), i64(11)}))
}
