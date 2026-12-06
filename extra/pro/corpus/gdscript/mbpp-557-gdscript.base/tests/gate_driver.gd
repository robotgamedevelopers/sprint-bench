# canary: sprint-corpus-52402fdd-01d6-4321-9c39-175ea70c36a0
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
    report("2e70303030".hex_decode().get_string_from_utf8().substr(1), "2e737472696e67".hex_decode().get_string_from_utf8().substr(1), false, Solution.solve_toggle_string("2e507974686f6e".hex_decode().get_string_from_utf8().substr(1)))
    report("2e70303031".hex_decode().get_string_from_utf8().substr(1), "2e737472696e67".hex_decode().get_string_from_utf8().substr(1), false, Solution.solve_toggle_string("2e50616e6772616d".hex_decode().get_string_from_utf8().substr(1)))
    report("2e70303032".hex_decode().get_string_from_utf8().substr(1), "2e737472696e67".hex_decode().get_string_from_utf8().substr(1), false, Solution.solve_toggle_string("2e4c4974744c45".hex_decode().get_string_from_utf8().substr(1)))
    report("2e70303033".hex_decode().get_string_from_utf8().substr(1), "2e737472696e67".hex_decode().get_string_from_utf8().substr(1), false, Solution.solve_toggle_string("2e".hex_decode().get_string_from_utf8().substr(1)))
    report("2e70303034".hex_decode().get_string_from_utf8().substr(1), "2e737472696e67".hex_decode().get_string_from_utf8().substr(1), false, Solution.solve_toggle_string("2e7645".hex_decode().get_string_from_utf8().substr(1)))
    report("2e70303035".hex_decode().get_string_from_utf8().substr(1), "2e737472696e67".hex_decode().get_string_from_utf8().substr(1), false, Solution.solve_toggle_string("2e755342".hex_decode().get_string_from_utf8().substr(1)))
    report("2e70303036".hex_decode().get_string_from_utf8().substr(1), "2e737472696e67".hex_decode().get_string_from_utf8().substr(1), false, Solution.solve_toggle_string("2e42755342".hex_decode().get_string_from_utf8().substr(1)))
    report("2e70303037".hex_decode().get_string_from_utf8().substr(1), "2e737472696e67".hex_decode().get_string_from_utf8().substr(1), false, Solution.solve_toggle_string("2e7542534242".hex_decode().get_string_from_utf8().substr(1)))
    report("2e70303038".hex_decode().get_string_from_utf8().substr(1), "2e737472696e67".hex_decode().get_string_from_utf8().substr(1), false, Solution.solve_toggle_string("2e4a75504178".hex_decode().get_string_from_utf8().substr(1)))
    report("2e70303039".hex_decode().get_string_from_utf8().substr(1), "2e737472696e67".hex_decode().get_string_from_utf8().substr(1), false, Solution.solve_toggle_string("2e754253424242".hex_decode().get_string_from_utf8().substr(1)))
    report("2e70303130".hex_decode().get_string_from_utf8().substr(1), "2e737472696e67".hex_decode().get_string_from_utf8().substr(1), false, Solution.solve_toggle_string("2e426165654261".hex_decode().get_string_from_utf8().substr(1)))
    report("2e70303131".hex_decode().get_string_from_utf8().substr(1), "2e737472696e67".hex_decode().get_string_from_utf8().substr(1), false, Solution.solve_toggle_string("2e457a654a516c524d".hex_decode().get_string_from_utf8().substr(1)))
    report("2e70303132".hex_decode().get_string_from_utf8().substr(1), "2e737472696e67".hex_decode().get_string_from_utf8().substr(1), false, Solution.solve_toggle_string("2e4275425342424242".hex_decode().get_string_from_utf8().substr(1)))
    report("2e70303133".hex_decode().get_string_from_utf8().substr(1), "2e737472696e67".hex_decode().get_string_from_utf8().substr(1), false, Solution.solve_toggle_string("2e4265654261614f4d46".hex_decode().get_string_from_utf8().substr(1)))
    report("2e70303134".hex_decode().get_string_from_utf8().substr(1), "2e737472696e67".hex_decode().get_string_from_utf8().substr(1), false, Solution.solve_toggle_string("2e4142434445464748494a4b4c544d4e4f595a".hex_decode().get_string_from_utf8().substr(1)))
    report("2e70303135".hex_decode().get_string_from_utf8().substr(1), "2e737472696e67".hex_decode().get_string_from_utf8().substr(1), false, Solution.solve_toggle_string("2e4142434445464748494a4b4c4d53545558595a".hex_decode().get_string_from_utf8().substr(1)))
    report("2e70303136".hex_decode().get_string_from_utf8().substr(1), "2e737472696e67".hex_decode().get_string_from_utf8().substr(1), false, Solution.solve_toggle_string("2e4142434445464748494a4b4c4d535455565758595a".hex_decode().get_string_from_utf8().substr(1)))
    report("2e70303137".hex_decode().get_string_from_utf8().substr(1), "2e737472696e67".hex_decode().get_string_from_utf8().substr(1), false, Solution.solve_toggle_string("2e4142434445464748494a4b4c4d4e4f50475152595a".hex_decode().get_string_from_utf8().substr(1)))
    report("2e70303138".hex_decode().get_string_from_utf8().substr(1), "2e737472696e67".hex_decode().get_string_from_utf8().substr(1), false, Solution.solve_toggle_string("2e4142434445464748494a4b4c4d4e4f50515253545556".hex_decode().get_string_from_utf8().substr(1)))
    report("2e70303139".hex_decode().get_string_from_utf8().substr(1), "2e737472696e67".hex_decode().get_string_from_utf8().substr(1), false, Solution.solve_toggle_string("2e4142434445464748494a4b4c4d4e4f505152535455565758595a".hex_decode().get_string_from_utf8().substr(1)))
    report("2e70303230".hex_decode().get_string_from_utf8().substr(1), "2e737472696e67".hex_decode().get_string_from_utf8().substr(1), false, Solution.solve_toggle_string("2e4142434445464748494a4b4c4d4e4f50515253545556485758595a".hex_decode().get_string_from_utf8().substr(1)))
    report("2e70303231".hex_decode().get_string_from_utf8().substr(1), "2e737472696e67".hex_decode().get_string_from_utf8().substr(1), false, Solution.solve_toggle_string("2e4142434445464748494a4b4c4d4e4f504751525354555656485758595a".hex_decode().get_string_from_utf8().substr(1)))
    report("2e70303232".hex_decode().get_string_from_utf8().substr(1), "2e737472696e67".hex_decode().get_string_from_utf8().substr(1), false, Solution.solve_toggle_string("2e4142434f4448494a4b4c4d4e4f505152535455565354555648575859595a".hex_decode().get_string_from_utf8().substr(1)))
    report("2e70303233".hex_decode().get_string_from_utf8().substr(1), "2e737472696e67".hex_decode().get_string_from_utf8().substr(1), false, Solution.solve_toggle_string("2e427553534142434f4448494a4b4c4d4e4f50515253545556485354555648575859595a42".hex_decode().get_string_from_utf8().substr(1)))
    report("2e70303234".hex_decode().get_string_from_utf8().substr(1), "2e737472696e67".hex_decode().get_string_from_utf8().substr(1), false, Solution.solve_toggle_string("2e427553534142434f4448494a4b444c4d4e4f50515253545556485354555648575859595a42".hex_decode().get_string_from_utf8().substr(1)))
    report("2e70303235".hex_decode().get_string_from_utf8().substr(1), "2e737472696e67".hex_decode().get_string_from_utf8().substr(1), false, Solution.solve_toggle_string("2e4142434445464748494a524142434445464748494a4b4c4d4e4f505152535455565354555648575958".hex_decode().get_string_from_utf8().substr(1)))
    report("2e70303236".hex_decode().get_string_from_utf8().substr(1), "2e737472696e67".hex_decode().get_string_from_utf8().substr(1), false, Solution.solve_toggle_string("2e4142434445464748494a524142434445464748494a4b4c4d4e4f50515253545556535455525648575958".hex_decode().get_string_from_utf8().substr(1)))
    quit()
