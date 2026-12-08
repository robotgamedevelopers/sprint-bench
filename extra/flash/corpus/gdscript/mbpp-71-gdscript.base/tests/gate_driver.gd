# canary: sprint-corpus-53f12dc3-3e75-42d5-982d-adf08e74fc52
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
    report("2e70303030".hex_decode().get_string_from_utf8().substr(1), ["2e6c697374".hex_decode().get_string_from_utf8().substr(1), "2e696e74".hex_decode().get_string_from_utf8().substr(1)], false, Solution.solve_comb_sort([5, 15, 37, 25, 79]))
    report("2e70303031".hex_decode().get_string_from_utf8().substr(1), ["2e6c697374".hex_decode().get_string_from_utf8().substr(1), "2e696e74".hex_decode().get_string_from_utf8().substr(1)], false, Solution.solve_comb_sort([41, 32, 15, 19, 22]))
    report("2e70303032".hex_decode().get_string_from_utf8().substr(1), ["2e6c697374".hex_decode().get_string_from_utf8().substr(1), "2e696e74".hex_decode().get_string_from_utf8().substr(1)], false, Solution.solve_comb_sort([99, 15, 13, 47]))
    report("2e70303033".hex_decode().get_string_from_utf8().substr(1), ["2e6c697374".hex_decode().get_string_from_utf8().substr(1), "2e696e74".hex_decode().get_string_from_utf8().substr(1)], false, Solution.solve_comb_sort([1, 2, 2, 3, 4, 7, 8, 8]))
    report("2e70303034".hex_decode().get_string_from_utf8().substr(1), ["2e6c697374".hex_decode().get_string_from_utf8().substr(1), "2e696e74".hex_decode().get_string_from_utf8().substr(1)], false, Solution.solve_comb_sort([1, 2, 3, 4, 4, 7, 8, 8]))
    report("2e70303035".hex_decode().get_string_from_utf8().substr(1), ["2e6c697374".hex_decode().get_string_from_utf8().substr(1), "2e696e74".hex_decode().get_string_from_utf8().substr(1)], false, Solution.solve_comb_sort([1, 2, 3, 4, 7, 8, 8, 77]))
    report("2e70303036".hex_decode().get_string_from_utf8().substr(1), ["2e6c697374".hex_decode().get_string_from_utf8().substr(1), "2e696e74".hex_decode().get_string_from_utf8().substr(1)], false, Solution.solve_comb_sort([500, 999, 1500, 3000]))
    report("2e70303037".hex_decode().get_string_from_utf8().substr(1), ["2e6c697374".hex_decode().get_string_from_utf8().substr(1), "2e696e74".hex_decode().get_string_from_utf8().substr(1)], false, Solution.solve_comb_sort([1, 2, 3, 4, 4, 4, 7, 7, 8]))
    report("2e70303038".hex_decode().get_string_from_utf8().substr(1), ["2e6c697374".hex_decode().get_string_from_utf8().substr(1), "2e696e74".hex_decode().get_string_from_utf8().substr(1)], false, Solution.solve_comb_sort([1, 2, 3, 4, 4, 7, 7, 8, 8]))
    report("2e70303039".hex_decode().get_string_from_utf8().substr(1), ["2e6c697374".hex_decode().get_string_from_utf8().substr(1), "2e696e74".hex_decode().get_string_from_utf8().substr(1)], false, Solution.solve_comb_sort([1, 2, 3, 4, 5, 6, 7, 8, 9, 10]))
    report("2e70303130".hex_decode().get_string_from_utf8().substr(1), ["2e6c697374".hex_decode().get_string_from_utf8().substr(1), "2e696e74".hex_decode().get_string_from_utf8().substr(1)], false, Solution.solve_comb_sort([1, 2, 3, 4, 4, 5, 7, 8, 9, 10]))
    report("2e70303131".hex_decode().get_string_from_utf8().substr(1), ["2e6c697374".hex_decode().get_string_from_utf8().substr(1), "2e696e74".hex_decode().get_string_from_utf8().substr(1)], false, Solution.solve_comb_sort([11, 11, 44, 55, 66, 89, 99]))
    report("2e70303132".hex_decode().get_string_from_utf8().substr(1), ["2e6c697374".hex_decode().get_string_from_utf8().substr(1), "2e696e74".hex_decode().get_string_from_utf8().substr(1)], false, Solution.solve_comb_sort([1, 2, 3, 4, 5, 6, 6, 7, 9, 9, 10]))
    report("2e70303133".hex_decode().get_string_from_utf8().substr(1), ["2e6c697374".hex_decode().get_string_from_utf8().substr(1), "2e696e74".hex_decode().get_string_from_utf8().substr(1)], false, Solution.solve_comb_sort([1, 2, 3, 4, 4, 5, 7, 8, 9, 9, 10]))
    report("2e70303134".hex_decode().get_string_from_utf8().substr(1), ["2e6c697374".hex_decode().get_string_from_utf8().substr(1), "2e696e74".hex_decode().get_string_from_utf8().substr(1)], false, Solution.solve_comb_sort([1, 2, 3, 4, 5, 6, 7, 8, 9, 9, 10]))
    report("2e70303135".hex_decode().get_string_from_utf8().substr(1), ["2e6c697374".hex_decode().get_string_from_utf8().substr(1), "2e696e74".hex_decode().get_string_from_utf8().substr(1)], false, Solution.solve_comb_sort([1, 2, 3, 4, 4, 5, 6, 7, 8, 9, 10]))
    report("2e70303136".hex_decode().get_string_from_utf8().substr(1), ["2e6c697374".hex_decode().get_string_from_utf8().substr(1), "2e696e74".hex_decode().get_string_from_utf8().substr(1)], false, Solution.solve_comb_sort([1, 2, 3, 4, 5, 6, 6, 8, 9, 9, 10]))
    report("2e70303137".hex_decode().get_string_from_utf8().substr(1), ["2e6c697374".hex_decode().get_string_from_utf8().substr(1), "2e696e74".hex_decode().get_string_from_utf8().substr(1)], false, Solution.solve_comb_sort([500, 999, 1500, 1500, 3000]))
    report("2e70303138".hex_decode().get_string_from_utf8().substr(1), ["2e6c697374".hex_decode().get_string_from_utf8().substr(1), "2e696e74".hex_decode().get_string_from_utf8().substr(1)], false, Solution.solve_comb_sort([500, 1000, 1500, 2000, 3000]))
    report("2e70303139".hex_decode().get_string_from_utf8().substr(1), ["2e6c697374".hex_decode().get_string_from_utf8().substr(1), "2e696e74".hex_decode().get_string_from_utf8().substr(1)], false, Solution.solve_comb_sort([11, 11, 44, 55, 66, 66, 89, 99]))
    report("2e70303230".hex_decode().get_string_from_utf8().substr(1), ["2e6c697374".hex_decode().get_string_from_utf8().substr(1), "2e696e74".hex_decode().get_string_from_utf8().substr(1)], false, Solution.solve_comb_sort([1, 2, 3, 4, 4, 5, 7, 8, 9, 10, 100]))
    report("2e70303231".hex_decode().get_string_from_utf8().substr(1), ["2e6c697374".hex_decode().get_string_from_utf8().substr(1), "2e696e74".hex_decode().get_string_from_utf8().substr(1)], false, Solution.solve_comb_sort([1, 2, 3, 4, 4, 5, 6, 7, 8, 9, 9, 10]))
    report("2e70303232".hex_decode().get_string_from_utf8().substr(1), ["2e6c697374".hex_decode().get_string_from_utf8().substr(1), "2e696e74".hex_decode().get_string_from_utf8().substr(1)], false, Solution.solve_comb_sort([1, 2, 3, 4, 5, 5, 6, 6, 8, 9, 9, 10]))
    report("2e70303233".hex_decode().get_string_from_utf8().substr(1), ["2e6c697374".hex_decode().get_string_from_utf8().substr(1), "2e696e74".hex_decode().get_string_from_utf8().substr(1)], false, Solution.solve_comb_sort([1, 2, 3, 4, 5, 6, 7, 7, 8, 9, 9, 10]))
    report("2e70303234".hex_decode().get_string_from_utf8().substr(1), ["2e6c697374".hex_decode().get_string_from_utf8().substr(1), "2e696e74".hex_decode().get_string_from_utf8().substr(1)], false, Solution.solve_comb_sort([2, 3, 4, 5, 6, 6, 7, 9, 9, 10, 6999]))
    report("2e70303235".hex_decode().get_string_from_utf8().substr(1), ["2e6c697374".hex_decode().get_string_from_utf8().substr(1), "2e696e74".hex_decode().get_string_from_utf8().substr(1)], false, Solution.solve_comb_sort([8, 11, 22, 33, 44, 66, 77, 88, 99]))
    report("2e70303236".hex_decode().get_string_from_utf8().substr(1), ["2e6c697374".hex_decode().get_string_from_utf8().substr(1), "2e696e74".hex_decode().get_string_from_utf8().substr(1)], false, Solution.solve_comb_sort([1, 2, 3, 4, 4, 5, 7, 8, 9, 9, 10, 99]))
    quit()
