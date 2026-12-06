# canary: sprint-corpus-2172984a-aa2c-4f60-951e-51c23b3ca60e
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
    report("2e70303030".hex_decode().get_string_from_utf8().substr(1), ["2e6c697374".hex_decode().get_string_from_utf8().substr(1), "2e696e74".hex_decode().get_string_from_utf8().substr(1)], false, Solution.solve_split_arr([12, 10, 5, 6, 52, 36], 2))
    report("2e70303031".hex_decode().get_string_from_utf8().substr(1), ["2e6c697374".hex_decode().get_string_from_utf8().substr(1), "2e696e74".hex_decode().get_string_from_utf8().substr(1)], false, Solution.solve_split_arr([1, 2, 3, 4], 1))
    report("2e70303032".hex_decode().get_string_from_utf8().substr(1), ["2e6c697374".hex_decode().get_string_from_utf8().substr(1), "2e696e74".hex_decode().get_string_from_utf8().substr(1)], false, Solution.solve_split_arr([0, 1, 2, 3, 4, 5, 6, 7], 3))
    report("2e70303033".hex_decode().get_string_from_utf8().substr(1), ["2e6c697374".hex_decode().get_string_from_utf8().substr(1), "2e696e74".hex_decode().get_string_from_utf8().substr(1)], false, Solution.solve_split_arr([], 0))
    report("2e70303034".hex_decode().get_string_from_utf8().substr(1), ["2e6c697374".hex_decode().get_string_from_utf8().substr(1), "2e696e74".hex_decode().get_string_from_utf8().substr(1)], false, Solution.solve_split_arr([1, 2, 3, 1, 2, 3], 3))
    report("2e70303035".hex_decode().get_string_from_utf8().substr(1), ["2e6c697374".hex_decode().get_string_from_utf8().substr(1), "2e696e74".hex_decode().get_string_from_utf8().substr(1)], false, Solution.solve_split_arr([1, 2, 3, 1, 2, 8], 3))
    report("2e70303036".hex_decode().get_string_from_utf8().substr(1), ["2e6c697374".hex_decode().get_string_from_utf8().substr(1), "2e696e74".hex_decode().get_string_from_utf8().substr(1)], false, Solution.solve_split_arr([1, 2, 3, 1, 2, 3], 4))
    report("2e70303037".hex_decode().get_string_from_utf8().substr(1), ["2e6c697374".hex_decode().get_string_from_utf8().substr(1), "2e696e74".hex_decode().get_string_from_utf8().substr(1)], false, Solution.solve_split_arr([1, 2, 3, 1, 2, 3], 5))
    report("2e70303038".hex_decode().get_string_from_utf8().substr(1), ["2e6c697374".hex_decode().get_string_from_utf8().substr(1), "2e696e74".hex_decode().get_string_from_utf8().substr(1)], false, Solution.solve_split_arr([7, 1, 2, 3, 1, 2, 3], 3))
    report("2e70303039".hex_decode().get_string_from_utf8().substr(1), ["2e6c697374".hex_decode().get_string_from_utf8().substr(1), "2e696e74".hex_decode().get_string_from_utf8().substr(1)], false, Solution.solve_split_arr([1, 2, 4, 3, 1, 2, 3], 4))
    report("2e70303130".hex_decode().get_string_from_utf8().substr(1), ["2e6c697374".hex_decode().get_string_from_utf8().substr(1), "2e696e74".hex_decode().get_string_from_utf8().substr(1)], false, Solution.solve_split_arr([7, 1, 2, 3, 1, 2, 3], 6))
    report("2e70303131".hex_decode().get_string_from_utf8().substr(1), ["2e6c697374".hex_decode().get_string_from_utf8().substr(1), "2e696e74".hex_decode().get_string_from_utf8().substr(1)], false, Solution.solve_split_arr([7, 1, 2, 3, 1, 2, 3, 3], 1))
    report("2e70303132".hex_decode().get_string_from_utf8().substr(1), ["2e6c697374".hex_decode().get_string_from_utf8().substr(1), "2e696e74".hex_decode().get_string_from_utf8().substr(1)], false, Solution.solve_split_arr([4, 6, 10, 8, 6, 4, 2, 8], 4))
    report("2e70303133".hex_decode().get_string_from_utf8().substr(1), ["2e6c697374".hex_decode().get_string_from_utf8().substr(1), "2e696e74".hex_decode().get_string_from_utf8().substr(1)], false, Solution.solve_split_arr([6, 8, 0, 8, 8, 4, 2, 0, 2], 0))
    report("2e70303134".hex_decode().get_string_from_utf8().substr(1), ["2e6c697374".hex_decode().get_string_from_utf8().substr(1), "2e696e74".hex_decode().get_string_from_utf8().substr(1)], false, Solution.solve_split_arr([0, 0, 75, 4, 5, 3, 58, 8], 0))
    report("2e70303135".hex_decode().get_string_from_utf8().substr(1), ["2e6c697374".hex_decode().get_string_from_utf8().substr(1), "2e696e74".hex_decode().get_string_from_utf8().substr(1)], false, Solution.solve_split_arr([4, 6, 8, 0, 8, 6, 4, 2, 0], 3))
    report("2e70303136".hex_decode().get_string_from_utf8().substr(1), ["2e6c697374".hex_decode().get_string_from_utf8().substr(1), "2e696e74".hex_decode().get_string_from_utf8().substr(1)], false, Solution.solve_split_arr([6, 8, 0, 8, 6, 8, 4, 2, 0], 3))
    report("2e70303137".hex_decode().get_string_from_utf8().substr(1), ["2e6c697374".hex_decode().get_string_from_utf8().substr(1), "2e696e74".hex_decode().get_string_from_utf8().substr(1)], false, Solution.solve_split_arr([2, 4, 6, 8, 10, 8, 6, 4, 2], 7))
    report("2e70303138".hex_decode().get_string_from_utf8().substr(1), ["2e6c697374".hex_decode().get_string_from_utf8().substr(1), "2e696e74".hex_decode().get_string_from_utf8().substr(1)], false, Solution.solve_split_arr([4, 6, 8, 10, 8, 6, 4, 2, 8], 7))
    report("2e70303139".hex_decode().get_string_from_utf8().substr(1), ["2e6c697374".hex_decode().get_string_from_utf8().substr(1), "2e696e74".hex_decode().get_string_from_utf8().substr(1)], false, Solution.solve_split_arr([4, 6, 8, 10, 8, 6, 4, 2, 8], 4))
    report("2e70303230".hex_decode().get_string_from_utf8().substr(1), ["2e6c697374".hex_decode().get_string_from_utf8().substr(1), "2e696e74".hex_decode().get_string_from_utf8().substr(1)], false, Solution.solve_split_arr([2, 4, 6, 8, 10, 8, 6, 4, 2], 4))
    report("2e70303231".hex_decode().get_string_from_utf8().substr(1), ["2e6c697374".hex_decode().get_string_from_utf8().substr(1), "2e696e74".hex_decode().get_string_from_utf8().substr(1)], false, Solution.solve_split_arr([4, 6, 8, 10, 8, 6, 4, 2, 8], 8))
    report("2e70303232".hex_decode().get_string_from_utf8().substr(1), ["2e6c697374".hex_decode().get_string_from_utf8().substr(1), "2e696e74".hex_decode().get_string_from_utf8().substr(1)], false, Solution.solve_split_arr([2, 8, 6, 8, 10, 8, 6, 4, 2], 7))
    report("2e70303233".hex_decode().get_string_from_utf8().substr(1), ["2e6c697374".hex_decode().get_string_from_utf8().substr(1), "2e696e74".hex_decode().get_string_from_utf8().substr(1)], false, Solution.solve_split_arr([7, 1, 2, 3, 1, 2, 3, 10, 3], 1))
    report("2e70303234".hex_decode().get_string_from_utf8().substr(1), ["2e6c697374".hex_decode().get_string_from_utf8().substr(1), "2e696e74".hex_decode().get_string_from_utf8().substr(1)], false, Solution.solve_split_arr([7, 1, 2, 3, 1, 2, 3, 10, 3], 0))
    report("2e70303235".hex_decode().get_string_from_utf8().substr(1), ["2e6c697374".hex_decode().get_string_from_utf8().substr(1), "2e696e74".hex_decode().get_string_from_utf8().substr(1)], false, Solution.solve_split_arr([2, 8, 6, 8, 10, 6, 4, 2, 6], 8))
    report("2e70303236".hex_decode().get_string_from_utf8().substr(1), ["2e6c697374".hex_decode().get_string_from_utf8().substr(1), "2e696e74".hex_decode().get_string_from_utf8().substr(1)], false, Solution.solve_split_arr([2, 4, 6, 8, 0, 8, 6, 4, 2, 0], 3))
    quit()
