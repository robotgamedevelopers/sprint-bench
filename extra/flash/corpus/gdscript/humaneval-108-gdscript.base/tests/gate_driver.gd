# canary: sprint-corpus-892120d0-ab46-403d-9cce-cfbd2b5f8d7c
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
    report("2e70303030".hex_decode().get_string_from_utf8().substr(1), "2e696e74".hex_decode().get_string_from_utf8().substr(1), false, Solution.solve_count_nums([]))
    report("2e70303031".hex_decode().get_string_from_utf8().substr(1), "2e696e74".hex_decode().get_string_from_utf8().substr(1), false, Solution.solve_count_nums([-1, -2, 0]))
    report("2e70303032".hex_decode().get_string_from_utf8().substr(1), "2e696e74".hex_decode().get_string_from_utf8().substr(1), false, Solution.solve_count_nums([1, 1, 2, -2, 3, 4, 5]))
    report("2e70303033".hex_decode().get_string_from_utf8().substr(1), "2e696e74".hex_decode().get_string_from_utf8().substr(1), false, Solution.solve_count_nums([1, 6, 9, -6, 0, 1, 5]))
    report("2e70303034".hex_decode().get_string_from_utf8().substr(1), "2e696e74".hex_decode().get_string_from_utf8().substr(1), false, Solution.solve_count_nums([1, 100, 98, -7, 1, -1]))
    report("2e70303035".hex_decode().get_string_from_utf8().substr(1), "2e696e74".hex_decode().get_string_from_utf8().substr(1), false, Solution.solve_count_nums([12, 23, 34, -45, -56, 0]))
    report("2e70303036".hex_decode().get_string_from_utf8().substr(1), "2e696e74".hex_decode().get_string_from_utf8().substr(1), false, Solution.solve_count_nums([0, 1]))
    report("2e70303037".hex_decode().get_string_from_utf8().substr(1), "2e696e74".hex_decode().get_string_from_utf8().substr(1), false, Solution.solve_count_nums([1]))
    report("2e70303038".hex_decode().get_string_from_utf8().substr(1), "2e696e74".hex_decode().get_string_from_utf8().substr(1), false, Solution.solve_count_nums([0]))
    report("2e70303039".hex_decode().get_string_from_utf8().substr(1), "2e696e74".hex_decode().get_string_from_utf8().substr(1), false, Solution.solve_count_nums([-7]))
    report("2e70303130".hex_decode().get_string_from_utf8().substr(1), "2e696e74".hex_decode().get_string_from_utf8().substr(1), false, Solution.solve_count_nums([42]))
    report("2e70303131".hex_decode().get_string_from_utf8().substr(1), "2e696e74".hex_decode().get_string_from_utf8().substr(1), false, Solution.solve_count_nums([0, 0]))
    report("2e70303132".hex_decode().get_string_from_utf8().substr(1), "2e696e74".hex_decode().get_string_from_utf8().substr(1), false, Solution.solve_count_nums([-30]))
    report("2e70303133".hex_decode().get_string_from_utf8().substr(1), "2e696e74".hex_decode().get_string_from_utf8().substr(1), false, Solution.solve_count_nums([-2, 0]))
    report("2e70303134".hex_decode().get_string_from_utf8().substr(1), "2e696e74".hex_decode().get_string_from_utf8().substr(1), false, Solution.solve_count_nums([0, 0, 0]))
    report("2e70303135".hex_decode().get_string_from_utf8().substr(1), "2e696e74".hex_decode().get_string_from_utf8().substr(1), false, Solution.solve_count_nums([0, 666]))
    report("2e70303136".hex_decode().get_string_from_utf8().substr(1), "2e696e74".hex_decode().get_string_from_utf8().substr(1), false, Solution.solve_count_nums([-1, 0, 1]))
    report("2e70303137".hex_decode().get_string_from_utf8().substr(1), "2e696e74".hex_decode().get_string_from_utf8().substr(1), false, Solution.solve_count_nums([0, 0, 0, 0]))
    report("2e70303138".hex_decode().get_string_from_utf8().substr(1), "2e696e74".hex_decode().get_string_from_utf8().substr(1), false, Solution.solve_count_nums([0, 1, -1, 0]))
    report("2e70303139".hex_decode().get_string_from_utf8().substr(1), "2e696e74".hex_decode().get_string_from_utf8().substr(1), false, Solution.solve_count_nums([-1, 0, 1, -1]))
    report("2e70303230".hex_decode().get_string_from_utf8().substr(1), "2e696e74".hex_decode().get_string_from_utf8().substr(1), false, Solution.solve_count_nums([0, 0, 0, 0, 0]))
    report("2e70303231".hex_decode().get_string_from_utf8().substr(1), "2e696e74".hex_decode().get_string_from_utf8().substr(1), false, Solution.solve_count_nums([0, -1, -20, 30]))
    report("2e70303232".hex_decode().get_string_from_utf8().substr(1), "2e696e74".hex_decode().get_string_from_utf8().substr(1), false, Solution.solve_count_nums([-1, 0, 1, -1, 0]))
    report("2e70303233".hex_decode().get_string_from_utf8().substr(1), "2e696e74".hex_decode().get_string_from_utf8().substr(1), false, Solution.solve_count_nums([99, -250, 375]))
    report("2e70303234".hex_decode().get_string_from_utf8().substr(1), "2e696e74".hex_decode().get_string_from_utf8().substr(1), false, Solution.solve_count_nums([0, 0, 0, 0, 0, 0]))
    report("2e70303235".hex_decode().get_string_from_utf8().substr(1), "2e696e74".hex_decode().get_string_from_utf8().substr(1), false, Solution.solve_count_nums([123, -456, 789]))
    report("2e70303236".hex_decode().get_string_from_utf8().substr(1), "2e696e74".hex_decode().get_string_from_utf8().substr(1), false, Solution.solve_count_nums([100, -250, 375]))
    report("2e70303237".hex_decode().get_string_from_utf8().substr(1), "2e696e74".hex_decode().get_string_from_utf8().substr(1), false, Solution.solve_count_nums([303, -404, -606]))
    report("2e70303238".hex_decode().get_string_from_utf8().substr(1), "2e696e74".hex_decode().get_string_from_utf8().substr(1), false, Solution.solve_count_nums([999, 666, -5555]))
    report("2e70303239".hex_decode().get_string_from_utf8().substr(1), "2e696e74".hex_decode().get_string_from_utf8().substr(1), false, Solution.solve_count_nums([0, 0, 0, 0, 0, 0, 0]))
    report("2e70303330".hex_decode().get_string_from_utf8().substr(1), "2e696e74".hex_decode().get_string_from_utf8().substr(1), false, Solution.solve_count_nums([-10, -20, -30, -40]))
    report("2e70303331".hex_decode().get_string_from_utf8().substr(1), "2e696e74".hex_decode().get_string_from_utf8().substr(1), false, Solution.solve_count_nums([-1, 303, 1, -1, 0, 1]))
    quit()
