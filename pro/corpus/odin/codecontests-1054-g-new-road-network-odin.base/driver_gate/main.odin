#+feature dynamic-literals
// canary: sprint-corpus-4bed7a3b-195f-4dc2-9a75-93a7b610e298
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
    call_road_network: proc([]string) -> []i64 = p.road_network
    emit("pub-0", call_road_network([]string{"0011", "1110", "0111"}))
    emit("pub-1", call_road_network([]string{"011", "101", "110"}))
}
