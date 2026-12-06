# canary: sprint-corpus-70f1179b-3831-453a-91b0-b53e9623767e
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
    report("2e70303030".hex_decode().get_string_from_utf8().substr(1), "2e666c6f6174".hex_decode().get_string_from_utf8().substr(1), false, Solution.solve_radian_degree(90))
    report("2e70303031".hex_decode().get_string_from_utf8().substr(1), "2e666c6f6174".hex_decode().get_string_from_utf8().substr(1), false, Solution.solve_radian_degree(60))
    report("2e70303032".hex_decode().get_string_from_utf8().substr(1), "2e666c6f6174".hex_decode().get_string_from_utf8().substr(1), false, Solution.solve_radian_degree(120))
    report("2e70303033".hex_decode().get_string_from_utf8().substr(1), "2e666c6f6174".hex_decode().get_string_from_utf8().substr(1), false, Solution.solve_radian_degree(0))
    report("2e70303034".hex_decode().get_string_from_utf8().substr(1), "2e666c6f6174".hex_decode().get_string_from_utf8().substr(1), false, Solution.solve_radian_degree(88))
    report("2e70303035".hex_decode().get_string_from_utf8().substr(1), "2e666c6f6174".hex_decode().get_string_from_utf8().substr(1), false, Solution.solve_radian_degree(44))
    report("2e70303036".hex_decode().get_string_from_utf8().substr(1), "2e666c6f6174".hex_decode().get_string_from_utf8().substr(1), false, Solution.solve_radian_degree(-88))
    report("2e70303037".hex_decode().get_string_from_utf8().substr(1), "2e666c6f6174".hex_decode().get_string_from_utf8().substr(1), false, Solution.solve_radian_degree(87))
    report("2e70303038".hex_decode().get_string_from_utf8().substr(1), "2e666c6f6174".hex_decode().get_string_from_utf8().substr(1), false, Solution.solve_radian_degree(32))
    report("2e70303039".hex_decode().get_string_from_utf8().substr(1), "2e666c6f6174".hex_decode().get_string_from_utf8().substr(1), false, Solution.solve_radian_degree(-261))
    report("2e70303130".hex_decode().get_string_from_utf8().substr(1), "2e666c6f6174".hex_decode().get_string_from_utf8().substr(1), false, Solution.solve_radian_degree(31))
    report("2e70303131".hex_decode().get_string_from_utf8().substr(1), "2e666c6f6174".hex_decode().get_string_from_utf8().substr(1), false, Solution.solve_radian_degree(86))
    report("2e70303132".hex_decode().get_string_from_utf8().substr(1), "2e666c6f6174".hex_decode().get_string_from_utf8().substr(1), false, Solution.solve_radian_degree(89))
    report("2e70303133".hex_decode().get_string_from_utf8().substr(1), "2e666c6f6174".hex_decode().get_string_from_utf8().substr(1), false, Solution.solve_radian_degree(85))
    report("2e70303134".hex_decode().get_string_from_utf8().substr(1), "2e666c6f6174".hex_decode().get_string_from_utf8().substr(1), false, Solution.solve_radian_degree(43))
    report("2e70303135".hex_decode().get_string_from_utf8().substr(1), "2e666c6f6174".hex_decode().get_string_from_utf8().substr(1), false, Solution.solve_radian_degree(18))
    report("2e70303136".hex_decode().get_string_from_utf8().substr(1), "2e666c6f6174".hex_decode().get_string_from_utf8().substr(1), false, Solution.solve_radian_degree(-82))
    report("2e70303137".hex_decode().get_string_from_utf8().substr(1), "2e666c6f6174".hex_decode().get_string_from_utf8().substr(1), false, Solution.solve_radian_degree(29))
    report("2e70303138".hex_decode().get_string_from_utf8().substr(1), "2e666c6f6174".hex_decode().get_string_from_utf8().substr(1), false, Solution.solve_radian_degree(42))
    report("2e70303139".hex_decode().get_string_from_utf8().substr(1), "2e666c6f6174".hex_decode().get_string_from_utf8().substr(1), false, Solution.solve_radian_degree(9))
    report("2e70303230".hex_decode().get_string_from_utf8().substr(1), "2e666c6f6174".hex_decode().get_string_from_utf8().substr(1), false, Solution.solve_radian_degree(28))
    report("2e70303231".hex_decode().get_string_from_utf8().substr(1), "2e666c6f6174".hex_decode().get_string_from_utf8().substr(1), false, Solution.solve_radian_degree(63))
    report("2e70303232".hex_decode().get_string_from_utf8().substr(1), "2e666c6f6174".hex_decode().get_string_from_utf8().substr(1), false, Solution.solve_radian_degree(91))
    report("2e70303233".hex_decode().get_string_from_utf8().substr(1), "2e666c6f6174".hex_decode().get_string_from_utf8().substr(1), false, Solution.solve_radian_degree(62))
    report("2e70303234".hex_decode().get_string_from_utf8().substr(1), "2e666c6f6174".hex_decode().get_string_from_utf8().substr(1), false, Solution.solve_radian_degree(-270))
    report("2e70303235".hex_decode().get_string_from_utf8().substr(1), "2e666c6f6174".hex_decode().get_string_from_utf8().substr(1), false, Solution.solve_radian_degree(-92))
    report("2e70303236".hex_decode().get_string_from_utf8().substr(1), "2e666c6f6174".hex_decode().get_string_from_utf8().substr(1), false, Solution.solve_radian_degree(-179))
    quit()
