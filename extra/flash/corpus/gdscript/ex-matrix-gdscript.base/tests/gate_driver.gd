# canary: sprint-corpus-a7aa4aa7-c606-4a12-9ce6-32baba9be6af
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
    if not signature_ok("solve_row", [TYPE_STRING, TYPE_INT], TYPE_ARRAY):
        push_error("Declared signature differs from the interface")
        quit(1)
        return
    if not signature_ok("solve_column", [TYPE_STRING, TYPE_INT], TYPE_ARRAY):
        push_error("Declared signature differs from the interface")
        quit(1)
        return
    report("2e70303031".hex_decode().get_string_from_utf8().substr(1), ["2e6c697374".hex_decode().get_string_from_utf8().substr(1), "2e696e74".hex_decode().get_string_from_utf8().substr(1)], false, Solution.solve_row("2e31".hex_decode().get_string_from_utf8().substr(1), 1))
    report("2e70303032".hex_decode().get_string_from_utf8().substr(1), ["2e6c697374".hex_decode().get_string_from_utf8().substr(1), "2e696e74".hex_decode().get_string_from_utf8().substr(1)], false, Solution.solve_row("2e3120320a332034".hex_decode().get_string_from_utf8().substr(1), 2))
    report("2e70303033".hex_decode().get_string_from_utf8().substr(1), ["2e6c697374".hex_decode().get_string_from_utf8().substr(1), "2e696e74".hex_decode().get_string_from_utf8().substr(1)], false, Solution.solve_row("2e3120320a3130203230".hex_decode().get_string_from_utf8().substr(1), 2))
    report("2e70303034".hex_decode().get_string_from_utf8().substr(1), ["2e6c697374".hex_decode().get_string_from_utf8().substr(1), "2e696e74".hex_decode().get_string_from_utf8().substr(1)], false, Solution.solve_row("2e31203220330a34203520360a37203820390a3820372036".hex_decode().get_string_from_utf8().substr(1), 4))
    report("2e70303035".hex_decode().get_string_from_utf8().substr(1), ["2e6c697374".hex_decode().get_string_from_utf8().substr(1), "2e696e74".hex_decode().get_string_from_utf8().substr(1)], false, Solution.solve_column("2e31".hex_decode().get_string_from_utf8().substr(1), 1))
    report("2e70303036".hex_decode().get_string_from_utf8().substr(1), ["2e6c697374".hex_decode().get_string_from_utf8().substr(1), "2e696e74".hex_decode().get_string_from_utf8().substr(1)], false, Solution.solve_column("2e31203220330a34203520360a3720382039".hex_decode().get_string_from_utf8().substr(1), 3))
    report("2e70303037".hex_decode().get_string_from_utf8().substr(1), ["2e6c697374".hex_decode().get_string_from_utf8().substr(1), "2e696e74".hex_decode().get_string_from_utf8().substr(1)], false, Solution.solve_column("2e312032203320340a352036203720380a39203820372036".hex_decode().get_string_from_utf8().substr(1), 4))
    report("2e70303038".hex_decode().get_string_from_utf8().substr(1), ["2e6c697374".hex_decode().get_string_from_utf8().substr(1), "2e696e74".hex_decode().get_string_from_utf8().substr(1)], false, Solution.solve_column("2e3839203139303320330a3138203320310a39203420383030".hex_decode().get_string_from_utf8().substr(1), 2))
    quit()
