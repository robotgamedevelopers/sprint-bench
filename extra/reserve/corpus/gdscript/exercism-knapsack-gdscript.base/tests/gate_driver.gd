# canary: sprint-corpus-3be6abe6-9129-445e-903e-9ce145729098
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

func signature_ok(method_name: String, args: Array, result: int) -> bool:
    var resource: Script = load("res://solution.gd")
    for method in resource.get_script_method_list():
        if str(method.name) != method_name:
            continue
        if (int(method.flags) & METHOD_FLAG_STATIC) == 0 or method.args.size() != args.size() or int(method["return"]["type"]) != result:
            return false
        for i in args.size():
            if int(method.args[i]["type"]) != args[i]:
                return false
        return true
    return false

func _init() -> void:
    if not signature_ok("solve_maximum_value", [TYPE_INT, TYPE_ARRAY, TYPE_ARRAY], TYPE_INT):
        push_error("Declared signature differs from the interface")
        quit(1)
        return
    report("2e70303031".hex_decode().get_string_from_utf8().substr(1), "2e696e74".hex_decode().get_string_from_utf8().substr(1), false, Solution.solve_maximum_value(100, [], []))
    report("2e70303032".hex_decode().get_string_from_utf8().substr(1), "2e696e74".hex_decode().get_string_from_utf8().substr(1), false, Solution.solve_maximum_value(10, [100], [1]))
    report("2e70303033".hex_decode().get_string_from_utf8().substr(1), "2e696e74".hex_decode().get_string_from_utf8().substr(1), false, Solution.solve_maximum_value(10, [2, 2, 2, 2, 10], [5, 5, 5, 5, 21]))
    report("2e70303034".hex_decode().get_string_from_utf8().substr(1), "2e696e74".hex_decode().get_string_from_utf8().substr(1), false, Solution.solve_maximum_value(10, [2, 2, 2, 2, 10], [20, 20, 20, 20, 50]))
    report("2e70303035".hex_decode().get_string_from_utf8().substr(1), "2e696e74".hex_decode().get_string_from_utf8().substr(1), false, Solution.solve_maximum_value(10, [5, 4, 6, 4], [10, 40, 30, 50]))
    report("2e70303036".hex_decode().get_string_from_utf8().substr(1), "2e696e74".hex_decode().get_string_from_utf8().substr(1), false, Solution.solve_maximum_value(104, [25, 35, 45, 5, 25, 3, 2, 2], [350, 400, 450, 20, 70, 8, 5, 5]))
    report("2e70303037".hex_decode().get_string_from_utf8().substr(1), "2e696e74".hex_decode().get_string_from_utf8().substr(1), false, Solution.solve_maximum_value(750, [70, 73, 77, 80, 82, 87, 90, 94, 98, 106, 110, 113, 115, 118, 120], [135, 139, 149, 150, 156, 163, 173, 184, 192, 201, 210, 214, 221, 229, 240]))
    quit()
