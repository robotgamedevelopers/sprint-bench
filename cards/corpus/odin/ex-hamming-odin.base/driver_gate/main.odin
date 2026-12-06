#+feature dynamic-literals
// canary: sprint-corpus-f4e7eb83-5543-4e25-9e65-ccc5cab68afb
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
    call_distance: proc(string, string) -> (i64, bool) = p.distance
    {
        v, ok := call_distance("", "")
        if ok { emit("p001", v) } else {
            fmt.printfln("@@case %s %s", "p001", `{"e":1}`)
        }
    }
    {
        v, ok := call_distance("A", "A")
        if ok { emit("p002", v) } else {
            fmt.printfln("@@case %s %s", "p002", `{"e":1}`)
        }
    }
    {
        v, ok := call_distance("G", "T")
        if ok { emit("p003", v) } else {
            fmt.printfln("@@case %s %s", "p003", `{"e":1}`)
        }
    }
    {
        v, ok := call_distance("GGACTGAAATCTG", "GGACTGAAATCTG")
        if ok { emit("p004", v) } else {
            fmt.printfln("@@case %s %s", "p004", `{"e":1}`)
        }
    }
    {
        v, ok := call_distance("GGACGGATTCTG", "AGGACGGATTCT")
        if ok { emit("p005", v) } else {
            fmt.printfln("@@case %s %s", "p005", `{"e":1}`)
        }
    }
    {
        v, ok := call_distance("AATG", "AAA")
        if ok { emit("p006", v) } else {
            fmt.printfln("@@case %s %s", "p006", `{"e":1}`)
        }
    }
    {
        v, ok := call_distance("ATA", "AGTG")
        if ok { emit("p007", v) } else {
            fmt.printfln("@@case %s %s", "p007", `{"e":1}`)
        }
    }
    {
        v, ok := call_distance("", "G")
        if ok { emit("p008", v) } else {
            fmt.printfln("@@case %s %s", "p008", `{"e":1}`)
        }
    }
    {
        v, ok := call_distance("G", "")
        if ok { emit("p009", v) } else {
            fmt.printfln("@@case %s %s", "p009", `{"e":1}`)
        }
    }
}
