#+feature dynamic-literals
// canary: sprint-corpus-99ca9547-a643-4ace-9fb5-b1baac72424a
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
    call_majority_finder: proc([]string) -> string = p.majority_finder
    emit("p001", call_majority_finder([]string{"Red", "Blue", "Red", "Red", "Yellow"}))
    emit("p002", call_majority_finder([]string{"Red", "Blue", "Green", "Yellow"}))
    emit("p003", call_majority_finder([]string{"Red", "Blue", "Red", "Green", "Red", "Yellow"}))
    emit("p004", call_majority_finder([]string{"Red", "Red", "Blue", "Blue", "Red", "Blue"}))
    emit("p005", call_majority_finder([]string{}))
}
