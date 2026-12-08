# canary: sprint-corpus-c0a38337-9844-4ee2-9e44-0e54f722d73a
extends SceneTree
const Solution = preload("res://solution.gd")

func valid(t: Variant, v: Variant) -> bool:
    if t is String:
        match t:
            "int": return typeof(v) == TYPE_INT
            "float": return (typeof(v) == TYPE_FLOAT or typeof(v) == TYPE_INT) and is_finite(float(v))
            "bool": return typeof(v) == TYPE_BOOL
            "string": return typeof(v) == TYPE_STRING
    match t[0]:
        "optional": return v == null or valid(t[1], v)
        "map":
            if not v is Dictionary: return false
            for k in v:
                if typeof(k) != TYPE_STRING or not valid(t[1], v[k]): return false
        "tuple":
            if not v is Array or v.size() != t.size() - 1: return false
            for i in range(v.size()):
                if not valid(t[i + 1], v[i]): return false
        "list", "set":
            if not v is Array: return false
            for e in v:
                if not valid(t[1], e): return false
        _: return false
    return true

# Decimal conversion in Godot can change the last bits of a double. Send its
# IEEE representation instead. Tag arrays and dictionaries so user keys are unrestricted.
func pack_result(v: Variant) -> Array:
    if typeof(v) == TYPE_FLOAT:
        var buf := PackedByteArray()
        buf.resize(8)
        buf.encode_double(0, v)
        return ["float", buf.hex_encode()]
    if v is Array:
        var items := []
        for item in v:
            items.append(pack_result(item))
        return ["array", items]
    if v is Dictionary:
        var items := {}
        for k in v:
            items[k] = pack_result(v[k])
        return ["map", items]
    return ["scalar", v]

func report(id: String, t: Variant, can_error: bool, v: Variant) -> void:
    var result: Dictionary
    if can_error and typeof(v) == TYPE_STRING_NAME and v == &"card_error":
        result = {"e": 1}
    elif valid(t, v):
        result = {"v": pack_result(v)}
    else:
        result = {"x": "unexpected result type"}
    print("@@gdcase " + id + " " + JSON.stringify(result, "", true, true))

func _init() -> void:
    report("2e70303030".hex_decode().get_string_from_utf8().substr(1), "2e737472696e67".hex_decode().get_string_from_utf8().substr(1), false, Solution.solve_fix_spaces("2e4578616d706c65".hex_decode().get_string_from_utf8().substr(1)))
    report("2e70303031".hex_decode().get_string_from_utf8().substr(1), "2e737472696e67".hex_decode().get_string_from_utf8().substr(1), false, Solution.solve_fix_spaces("2e4d7564617369722048616e696620".hex_decode().get_string_from_utf8().substr(1)))
    report("2e70303032".hex_decode().get_string_from_utf8().substr(1), "2e737472696e67".hex_decode().get_string_from_utf8().substr(1), false, Solution.solve_fix_spaces("2e59656c6c6f772059656c6c6f7720204469727479202046656c6c6f77".hex_decode().get_string_from_utf8().substr(1)))
    report("2e70303033".hex_decode().get_string_from_utf8().substr(1), "2e737472696e67".hex_decode().get_string_from_utf8().substr(1), false, Solution.solve_fix_spaces("2e4578612020206d706c65".hex_decode().get_string_from_utf8().substr(1)))
    report("2e70303034".hex_decode().get_string_from_utf8().substr(1), "2e737472696e67".hex_decode().get_string_from_utf8().substr(1), false, Solution.solve_fix_spaces("2e202020457861203120322032206d706c65".hex_decode().get_string_from_utf8().substr(1)))
    report("2e70303035".hex_decode().get_string_from_utf8().substr(1), "2e737472696e67".hex_decode().get_string_from_utf8().substr(1), false, Solution.solve_fix_spaces("2e".hex_decode().get_string_from_utf8().substr(1)))
    report("2e70303036".hex_decode().get_string_from_utf8().substr(1), "2e737472696e67".hex_decode().get_string_from_utf8().substr(1), false, Solution.solve_fix_spaces("2e32".hex_decode().get_string_from_utf8().substr(1)))
    report("2e70303037".hex_decode().get_string_from_utf8().substr(1), "2e737472696e67".hex_decode().get_string_from_utf8().substr(1), false, Solution.solve_fix_spaces("2e31".hex_decode().get_string_from_utf8().substr(1)))
    report("2e70303038".hex_decode().get_string_from_utf8().substr(1), "2e737472696e67".hex_decode().get_string_from_utf8().substr(1), false, Solution.solve_fix_spaces("2e45".hex_decode().get_string_from_utf8().substr(1)))
    report("2e70303039".hex_decode().get_string_from_utf8().substr(1), "2e737472696e67".hex_decode().get_string_from_utf8().substr(1), false, Solution.solve_fix_spaces("2e52".hex_decode().get_string_from_utf8().substr(1)))
    report("2e70303130".hex_decode().get_string_from_utf8().substr(1), "2e737472696e67".hex_decode().get_string_from_utf8().substr(1), false, Solution.solve_fix_spaces("2e73".hex_decode().get_string_from_utf8().substr(1)))
    report("2e70303131".hex_decode().get_string_from_utf8().substr(1), "2e737472696e67".hex_decode().get_string_from_utf8().substr(1), false, Solution.solve_fix_spaces("2e33".hex_decode().get_string_from_utf8().substr(1)))
    report("2e70303132".hex_decode().get_string_from_utf8().substr(1), "2e737472696e67".hex_decode().get_string_from_utf8().substr(1), false, Solution.solve_fix_spaces("2e68".hex_decode().get_string_from_utf8().substr(1)))
    report("2e70303133".hex_decode().get_string_from_utf8().substr(1), "2e737472696e67".hex_decode().get_string_from_utf8().substr(1), false, Solution.solve_fix_spaces("2e54".hex_decode().get_string_from_utf8().substr(1)))
    report("2e70303134".hex_decode().get_string_from_utf8().substr(1), "2e737472696e67".hex_decode().get_string_from_utf8().substr(1), false, Solution.solve_fix_spaces("2e6e".hex_decode().get_string_from_utf8().substr(1)))
    report("2e70303135".hex_decode().get_string_from_utf8().substr(1), "2e737472696e67".hex_decode().get_string_from_utf8().substr(1), false, Solution.solve_fix_spaces("2e20".hex_decode().get_string_from_utf8().substr(1)))
    report("2e70303136".hex_decode().get_string_from_utf8().substr(1), "2e737472696e67".hex_decode().get_string_from_utf8().substr(1), false, Solution.solve_fix_spaces("2e6d".hex_decode().get_string_from_utf8().substr(1)))
    report("2e70303137".hex_decode().get_string_from_utf8().substr(1), "2e737472696e67".hex_decode().get_string_from_utf8().substr(1), false, Solution.solve_fix_spaces("2e65".hex_decode().get_string_from_utf8().substr(1)))
    report("2e70303138".hex_decode().get_string_from_utf8().substr(1), "2e737472696e67".hex_decode().get_string_from_utf8().substr(1), false, Solution.solve_fix_spaces("2e61".hex_decode().get_string_from_utf8().substr(1)))
    report("2e70303139".hex_decode().get_string_from_utf8().substr(1), "2e737472696e67".hex_decode().get_string_from_utf8().substr(1), false, Solution.solve_fix_spaces("2e696e".hex_decode().get_string_from_utf8().substr(1)))
    report("2e70303230".hex_decode().get_string_from_utf8().substr(1), "2e737472696e67".hex_decode().get_string_from_utf8().substr(1), false, Solution.solve_fix_spaces("2e202020".hex_decode().get_string_from_utf8().substr(1)))
    report("2e70303231".hex_decode().get_string_from_utf8().substr(1), "2e737472696e67".hex_decode().get_string_from_utf8().substr(1), false, Solution.solve_fix_spaces("2e6773".hex_decode().get_string_from_utf8().substr(1)))
    report("2e70303232".hex_decode().get_string_from_utf8().substr(1), "2e737472696e67".hex_decode().get_string_from_utf8().substr(1), false, Solution.solve_fix_spaces("2e2020".hex_decode().get_string_from_utf8().substr(1)))
    report("2e70303233".hex_decode().get_string_from_utf8().substr(1), "2e737472696e67".hex_decode().get_string_from_utf8().substr(1), false, Solution.solve_fix_spaces("2e3131".hex_decode().get_string_from_utf8().substr(1)))
    report("2e70303234".hex_decode().get_string_from_utf8().substr(1), "2e737472696e67".hex_decode().get_string_from_utf8().substr(1), false, Solution.solve_fix_spaces("2e776f".hex_decode().get_string_from_utf8().substr(1)))
    report("2e70303235".hex_decode().get_string_from_utf8().substr(1), "2e737472696e67".hex_decode().get_string_from_utf8().substr(1), false, Solution.solve_fix_spaces("2e6868".hex_decode().get_string_from_utf8().substr(1)))
    report("2e70303236".hex_decode().get_string_from_utf8().substr(1), "2e737472696e67".hex_decode().get_string_from_utf8().substr(1), false, Solution.solve_fix_spaces("2e6873".hex_decode().get_string_from_utf8().substr(1)))
    report("2e70303237".hex_decode().get_string_from_utf8().substr(1), "2e737472696e67".hex_decode().get_string_from_utf8().substr(1), false, Solution.solve_fix_spaces("2e2d45".hex_decode().get_string_from_utf8().substr(1)))
    report("2e70303238".hex_decode().get_string_from_utf8().substr(1), "2e737472696e67".hex_decode().get_string_from_utf8().substr(1), false, Solution.solve_fix_spaces("2e7373".hex_decode().get_string_from_utf8().substr(1)))
    quit()
