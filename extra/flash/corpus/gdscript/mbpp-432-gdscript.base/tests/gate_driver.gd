# canary: sprint-corpus-2df9066f-5993-49fe-9de0-4a55987de9c2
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
    report("2e70303030".hex_decode().get_string_from_utf8().substr(1), "2e666c6f6174".hex_decode().get_string_from_utf8().substr(1), false, Solution.solve_median_trapezium(15, 25, 35))
    report("2e70303031".hex_decode().get_string_from_utf8().substr(1), "2e666c6f6174".hex_decode().get_string_from_utf8().substr(1), false, Solution.solve_median_trapezium(10, 20, 30))
    report("2e70303032".hex_decode().get_string_from_utf8().substr(1), "2e666c6f6174".hex_decode().get_string_from_utf8().substr(1), false, Solution.solve_median_trapezium(6, 9, 4))
    report("2e70303033".hex_decode().get_string_from_utf8().substr(1), "2e666c6f6174".hex_decode().get_string_from_utf8().substr(1), false, Solution.solve_median_trapezium(0, 0, 0))
    report("2e70303034".hex_decode().get_string_from_utf8().substr(1), "2e666c6f6174".hex_decode().get_string_from_utf8().substr(1), false, Solution.solve_median_trapezium(-88, 0, 0))
    report("2e70303035".hex_decode().get_string_from_utf8().substr(1), "2e666c6f6174".hex_decode().get_string_from_utf8().substr(1), false, Solution.solve_median_trapezium(-88, 0, -88))
    report("2e70303036".hex_decode().get_string_from_utf8().substr(1), "2e666c6f6174".hex_decode().get_string_from_utf8().substr(1), false, Solution.solve_median_trapezium(1, 0, 1000000))
    report("2e70303037".hex_decode().get_string_from_utf8().substr(1), "2e666c6f6174".hex_decode().get_string_from_utf8().substr(1), false, Solution.solve_median_trapezium(0, 999999, 1000000))
    report("2e70303038".hex_decode().get_string_from_utf8().substr(1), "2e666c6f6174".hex_decode().get_string_from_utf8().substr(1), false, Solution.solve_median_trapezium(0, 1000000, 999998))
    report("2e70303039".hex_decode().get_string_from_utf8().substr(1), "2e666c6f6174".hex_decode().get_string_from_utf8().substr(1), false, Solution.solve_median_trapezium(1000001, 0, 1000000))
    report("2e70303130".hex_decode().get_string_from_utf8().substr(1), "2e666c6f6174".hex_decode().get_string_from_utf8().substr(1), false, Solution.solve_median_trapezium(1000000, 0, 1000000))
    report("2e70303131".hex_decode().get_string_from_utf8().substr(1), "2e666c6f6174".hex_decode().get_string_from_utf8().substr(1), false, Solution.solve_median_trapezium(1000001, 1000000, 0))
    report("2e70303132".hex_decode().get_string_from_utf8().substr(1), "2e666c6f6174".hex_decode().get_string_from_utf8().substr(1), false, Solution.solve_median_trapezium(0, 10000001, 1000000))
    report("2e70303133".hex_decode().get_string_from_utf8().substr(1), "2e666c6f6174".hex_decode().get_string_from_utf8().substr(1), false, Solution.solve_median_trapezium(-88, 999999, 10000001))
    report("2e70303134".hex_decode().get_string_from_utf8().substr(1), "2e666c6f6174".hex_decode().get_string_from_utf8().substr(1), false, Solution.solve_median_trapezium(10000000, 1000001, 1))
    report("2e70303135".hex_decode().get_string_from_utf8().substr(1), "2e666c6f6174".hex_decode().get_string_from_utf8().substr(1), false, Solution.solve_median_trapezium(-88, 1000000, 1000000))
    report("2e70303136".hex_decode().get_string_from_utf8().substr(1), "2e666c6f6174".hex_decode().get_string_from_utf8().substr(1), false, Solution.solve_median_trapezium(0, 10000002, 10000002))
    report("2e70303137".hex_decode().get_string_from_utf8().substr(1), "2e666c6f6174".hex_decode().get_string_from_utf8().substr(1), false, Solution.solve_median_trapezium(9999999, 10000001, 0))
    report("2e70303138".hex_decode().get_string_from_utf8().substr(1), "2e666c6f6174".hex_decode().get_string_from_utf8().substr(1), false, Solution.solve_median_trapezium(0, 10000001, 10000001))
    report("2e70303139".hex_decode().get_string_from_utf8().substr(1), "2e666c6f6174".hex_decode().get_string_from_utf8().substr(1), false, Solution.solve_median_trapezium(999997, 999998, 999997))
    report("2e70303230".hex_decode().get_string_from_utf8().substr(1), "2e666c6f6174".hex_decode().get_string_from_utf8().substr(1), false, Solution.solve_median_trapezium(1000001, 999997, 999998))
    report("2e70303231".hex_decode().get_string_from_utf8().substr(1), "2e666c6f6174".hex_decode().get_string_from_utf8().substr(1), false, Solution.solve_median_trapezium(-88, 10000000, 1000000))
    report("2e70303232".hex_decode().get_string_from_utf8().substr(1), "2e666c6f6174".hex_decode().get_string_from_utf8().substr(1), false, Solution.solve_median_trapezium(999999, 1000000, 1000000))
    report("2e70303233".hex_decode().get_string_from_utf8().substr(1), "2e666c6f6174".hex_decode().get_string_from_utf8().substr(1), false, Solution.solve_median_trapezium(1000000, 999999, 1000000))
    report("2e70303234".hex_decode().get_string_from_utf8().substr(1), "2e666c6f6174".hex_decode().get_string_from_utf8().substr(1), false, Solution.solve_median_trapezium(999997, 1000001, 1000001))
    report("2e70303235".hex_decode().get_string_from_utf8().substr(1), "2e666c6f6174".hex_decode().get_string_from_utf8().substr(1), false, Solution.solve_median_trapezium(999997, 999998, 10000000))
    report("2e70303236".hex_decode().get_string_from_utf8().substr(1), "2e666c6f6174".hex_decode().get_string_from_utf8().substr(1), false, Solution.solve_median_trapezium(999999, 1000000, 10000001))
    quit()
