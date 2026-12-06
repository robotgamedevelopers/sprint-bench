# canary: sprint-corpus-5074a47c-3f72-42a0-9d2a-476ca2cd8a3a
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
    report("2e70303030".hex_decode().get_string_from_utf8().substr(1), "2e737472696e67".hex_decode().get_string_from_utf8().substr(1), false, Solution.solve_replace_specialchar("2e507974686f6e206c616e67756167652c2050726f6772616d6d696e67206c616e67756167652e".hex_decode().get_string_from_utf8().substr(1)))
    report("2e70303031".hex_decode().get_string_from_utf8().substr(1), "2e737472696e67".hex_decode().get_string_from_utf8().substr(1), false, Solution.solve_replace_specialchar("2e61206220632c6420652066".hex_decode().get_string_from_utf8().substr(1)))
    report("2e70303032".hex_decode().get_string_from_utf8().substr(1), "2e737472696e67".hex_decode().get_string_from_utf8().substr(1), false, Solution.solve_replace_specialchar("2e72616d20726573686d612c72616d20726168696d".hex_decode().get_string_from_utf8().substr(1)))
    report("2e70303033".hex_decode().get_string_from_utf8().substr(1), "2e737472696e67".hex_decode().get_string_from_utf8().substr(1), false, Solution.solve_replace_specialchar("2e".hex_decode().get_string_from_utf8().substr(1)))
    report("2e70303034".hex_decode().get_string_from_utf8().substr(1), "2e737472696e67".hex_decode().get_string_from_utf8().substr(1), false, Solution.solve_replace_specialchar("2e63".hex_decode().get_string_from_utf8().substr(1)))
    report("2e70303035".hex_decode().get_string_from_utf8().substr(1), "2e737472696e67".hex_decode().get_string_from_utf8().substr(1), false, Solution.solve_replace_specialchar("2e4974".hex_decode().get_string_from_utf8().substr(1)))
    report("2e70303036".hex_decode().get_string_from_utf8().substr(1), "2e737472696e67".hex_decode().get_string_from_utf8().substr(1), false, Solution.solve_replace_specialchar("2e6973".hex_decode().get_string_from_utf8().substr(1)))
    report("2e70303037".hex_decode().get_string_from_utf8().substr(1), "2e737472696e67".hex_decode().get_string_from_utf8().substr(1), false, Solution.solve_replace_specialchar("2e4e6f".hex_decode().get_string_from_utf8().substr(1)))
    report("2e70303038".hex_decode().get_string_from_utf8().substr(1), "2e737472696e67".hex_decode().get_string_from_utf8().substr(1), false, Solution.solve_replace_specialchar("2e2e2e2e".hex_decode().get_string_from_utf8().substr(1)))
    report("2e70303039".hex_decode().get_string_from_utf8().substr(1), "2e737472696e67".hex_decode().get_string_from_utf8().substr(1), false, Solution.solve_replace_specialchar("2e352e36".hex_decode().get_string_from_utf8().substr(1)))
    report("2e70303130".hex_decode().get_string_from_utf8().substr(1), "2e737472696e67".hex_decode().get_string_from_utf8().substr(1), false, Solution.solve_replace_specialchar("2e686173".hex_decode().get_string_from_utf8().substr(1)))
    report("2e70303131".hex_decode().get_string_from_utf8().substr(1), "2e737472696e67".hex_decode().get_string_from_utf8().substr(1), false, Solution.solve_replace_specialchar("2e616e64".hex_decode().get_string_from_utf8().substr(1)))
    report("2e70303132".hex_decode().get_string_from_utf8().substr(1), "2e737472696e67".hex_decode().get_string_from_utf8().substr(1), false, Solution.solve_replace_specialchar("2e312e32".hex_decode().get_string_from_utf8().substr(1)))
    report("2e70303133".hex_decode().get_string_from_utf8().substr(1), "2e737472696e67".hex_decode().get_string_from_utf8().substr(1), false, Solution.solve_replace_specialchar("2e646f742e".hex_decode().get_string_from_utf8().substr(1)))
    report("2e70303134".hex_decode().get_string_from_utf8().substr(1), "2e737472696e67".hex_decode().get_string_from_utf8().substr(1), false, Solution.solve_replace_specialchar("2e54686973".hex_decode().get_string_from_utf8().substr(1)))
    report("2e70303135".hex_decode().get_string_from_utf8().substr(1), "2e737472696e67".hex_decode().get_string_from_utf8().substr(1), false, Solution.solve_replace_specialchar("2e636f6e64".hex_decode().get_string_from_utf8().substr(1)))
    report("2e70303136".hex_decode().get_string_from_utf8().substr(1), "2e737472696e67".hex_decode().get_string_from_utf8().substr(1), false, Solution.solve_replace_specialchar("2e56577457".hex_decode().get_string_from_utf8().substr(1)))
    report("2e70303137".hex_decode().get_string_from_utf8().substr(1), "2e737472696e67".hex_decode().get_string_from_utf8().substr(1), false, Solution.solve_replace_specialchar("2e312c3264".hex_decode().get_string_from_utf8().substr(1)))
    report("2e70303138".hex_decode().get_string_from_utf8().substr(1), "2e737472696e67".hex_decode().get_string_from_utf8().substr(1), false, Solution.solve_replace_specialchar("2e2e2e2e2e".hex_decode().get_string_from_utf8().substr(1)))
    report("2e70303139".hex_decode().get_string_from_utf8().substr(1), "2e737472696e67".hex_decode().get_string_from_utf8().substr(1), false, Solution.solve_replace_specialchar("2e35352e36".hex_decode().get_string_from_utf8().substr(1)))
    report("2e70303230".hex_decode().get_string_from_utf8().substr(1), "2e737472696e67".hex_decode().get_string_from_utf8().substr(1), false, Solution.solve_replace_specialchar("2e636f6d61".hex_decode().get_string_from_utf8().substr(1)))
    report("2e70303231".hex_decode().get_string_from_utf8().substr(1), "2e737472696e67".hex_decode().get_string_from_utf8().substr(1), false, Solution.solve_replace_specialchar("2e636f6f6e64".hex_decode().get_string_from_utf8().substr(1)))
    report("2e70303232".hex_decode().get_string_from_utf8().substr(1), "2e737472696e67".hex_decode().get_string_from_utf8().substr(1), false, Solution.solve_replace_specialchar("2e636f6d6d61".hex_decode().get_string_from_utf8().substr(1)))
    report("2e70303233".hex_decode().get_string_from_utf8().substr(1), "2e737472696e67".hex_decode().get_string_from_utf8().substr(1), false, Solution.solve_replace_specialchar("2e332c352e36".hex_decode().get_string_from_utf8().substr(1)))
    report("2e70303234".hex_decode().get_string_from_utf8().substr(1), "2e737472696e67".hex_decode().get_string_from_utf8().substr(1), false, Solution.solve_replace_specialchar("2e5454686973".hex_decode().get_string_from_utf8().substr(1)))
    report("2e70303235".hex_decode().get_string_from_utf8().substr(1), "2e737472696e67".hex_decode().get_string_from_utf8().substr(1), false, Solution.solve_replace_specialchar("2e332c353435".hex_decode().get_string_from_utf8().substr(1)))
    report("2e70303236".hex_decode().get_string_from_utf8().substr(1), "2e737472696e67".hex_decode().get_string_from_utf8().substr(1), false, Solution.solve_replace_specialchar("2e5657577457".hex_decode().get_string_from_utf8().substr(1)))
    quit()
