# canary: sprint-corpus-624e21c6-7efd-4631-9fc1-0679f15d0dce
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
    report("2e70303030".hex_decode().get_string_from_utf8().substr(1), "2e626f6f6c".hex_decode().get_string_from_utf8().substr(1), false, Solution.solve_check_if_last_char_is_a_letter("2e6170706c65".hex_decode().get_string_from_utf8().substr(1)))
    report("2e70303031".hex_decode().get_string_from_utf8().substr(1), "2e626f6f6c".hex_decode().get_string_from_utf8().substr(1), false, Solution.solve_check_if_last_char_is_a_letter("2e6170706c652070692065".hex_decode().get_string_from_utf8().substr(1)))
    report("2e70303032".hex_decode().get_string_from_utf8().substr(1), "2e626f6f6c".hex_decode().get_string_from_utf8().substr(1), false, Solution.solve_check_if_last_char_is_a_letter("2e6565656565".hex_decode().get_string_from_utf8().substr(1)))
    report("2e70303033".hex_decode().get_string_from_utf8().substr(1), "2e626f6f6c".hex_decode().get_string_from_utf8().substr(1), false, Solution.solve_check_if_last_char_is_a_letter("2e41".hex_decode().get_string_from_utf8().substr(1)))
    report("2e70303034".hex_decode().get_string_from_utf8().substr(1), "2e626f6f6c".hex_decode().get_string_from_utf8().substr(1), false, Solution.solve_check_if_last_char_is_a_letter("2e50756d706b696e2070696520".hex_decode().get_string_from_utf8().substr(1)))
    report("2e70303035".hex_decode().get_string_from_utf8().substr(1), "2e626f6f6c".hex_decode().get_string_from_utf8().substr(1), false, Solution.solve_check_if_last_char_is_a_letter("2e50756d706b696e207069652031".hex_decode().get_string_from_utf8().substr(1)))
    report("2e70303036".hex_decode().get_string_from_utf8().substr(1), "2e626f6f6c".hex_decode().get_string_from_utf8().substr(1), false, Solution.solve_check_if_last_char_is_a_letter("2e".hex_decode().get_string_from_utf8().substr(1)))
    report("2e70303037".hex_decode().get_string_from_utf8().substr(1), "2e626f6f6c".hex_decode().get_string_from_utf8().substr(1), false, Solution.solve_check_if_last_char_is_a_letter("2e6565656565206520".hex_decode().get_string_from_utf8().substr(1)))
    report("2e70303038".hex_decode().get_string_from_utf8().substr(1), "2e626f6f6c".hex_decode().get_string_from_utf8().substr(1), false, Solution.solve_check_if_last_char_is_a_letter("2e6170706c6520706965".hex_decode().get_string_from_utf8().substr(1)))
    report("2e70303039".hex_decode().get_string_from_utf8().substr(1), "2e626f6f6c".hex_decode().get_string_from_utf8().substr(1), false, Solution.solve_check_if_last_char_is_a_letter("2e6170706c65207069206520".hex_decode().get_string_from_utf8().substr(1)))
    report("2e70303130".hex_decode().get_string_from_utf8().substr(1), "2e626f6f6c".hex_decode().get_string_from_utf8().substr(1), false, Solution.solve_check_if_last_char_is_a_letter("2e70".hex_decode().get_string_from_utf8().substr(1)))
    report("2e70303131".hex_decode().get_string_from_utf8().substr(1), "2e626f6f6c".hex_decode().get_string_from_utf8().substr(1), false, Solution.solve_check_if_last_char_is_a_letter("2e61".hex_decode().get_string_from_utf8().substr(1)))
    report("2e70303132".hex_decode().get_string_from_utf8().substr(1), "2e626f6f6c".hex_decode().get_string_from_utf8().substr(1), false, Solution.solve_check_if_last_char_is_a_letter("2e6e".hex_decode().get_string_from_utf8().substr(1)))
    report("2e70303133".hex_decode().get_string_from_utf8().substr(1), "2e626f6f6c".hex_decode().get_string_from_utf8().substr(1), false, Solution.solve_check_if_last_char_is_a_letter("2e64".hex_decode().get_string_from_utf8().substr(1)))
    report("2e70303134".hex_decode().get_string_from_utf8().substr(1), "2e626f6f6c".hex_decode().get_string_from_utf8().substr(1), false, Solution.solve_check_if_last_char_is_a_letter("2e74".hex_decode().get_string_from_utf8().substr(1)))
    report("2e70303135".hex_decode().get_string_from_utf8().substr(1), "2e626f6f6c".hex_decode().get_string_from_utf8().substr(1), false, Solution.solve_check_if_last_char_is_a_letter("2e69".hex_decode().get_string_from_utf8().substr(1)))
    report("2e70303136".hex_decode().get_string_from_utf8().substr(1), "2e626f6f6c".hex_decode().get_string_from_utf8().substr(1), false, Solution.solve_check_if_last_char_is_a_letter("2e5a".hex_decode().get_string_from_utf8().substr(1)))
    report("2e70303137".hex_decode().get_string_from_utf8().substr(1), "2e626f6f6c".hex_decode().get_string_from_utf8().substr(1), false, Solution.solve_check_if_last_char_is_a_letter("2e65".hex_decode().get_string_from_utf8().substr(1)))
    report("2e70303138".hex_decode().get_string_from_utf8().substr(1), "2e626f6f6c".hex_decode().get_string_from_utf8().substr(1), false, Solution.solve_check_if_last_char_is_a_letter("2e21".hex_decode().get_string_from_utf8().substr(1)))
    report("2e70303139".hex_decode().get_string_from_utf8().substr(1), "2e626f6f6c".hex_decode().get_string_from_utf8().substr(1), false, Solution.solve_check_if_last_char_is_a_letter("2e2e".hex_decode().get_string_from_utf8().substr(1)))
    report("2e70303230".hex_decode().get_string_from_utf8().substr(1), "2e626f6f6c".hex_decode().get_string_from_utf8().substr(1), false, Solution.solve_check_if_last_char_is_a_letter("2e20".hex_decode().get_string_from_utf8().substr(1)))
    report("2e70303231".hex_decode().get_string_from_utf8().substr(1), "2e626f6f6c".hex_decode().get_string_from_utf8().substr(1), false, Solution.solve_check_if_last_char_is_a_letter("2e31".hex_decode().get_string_from_utf8().substr(1)))
    report("2e70303232".hex_decode().get_string_from_utf8().substr(1), "2e626f6f6c".hex_decode().get_string_from_utf8().substr(1), false, Solution.solve_check_if_last_char_is_a_letter("2e3132".hex_decode().get_string_from_utf8().substr(1)))
    report("2e70303233".hex_decode().get_string_from_utf8().substr(1), "2e626f6f6c".hex_decode().get_string_from_utf8().substr(1), false, Solution.solve_check_if_last_char_is_a_letter("2e3231".hex_decode().get_string_from_utf8().substr(1)))
    report("2e70303234".hex_decode().get_string_from_utf8().substr(1), "2e626f6f6c".hex_decode().get_string_from_utf8().substr(1), false, Solution.solve_check_if_last_char_is_a_letter("2e7069".hex_decode().get_string_from_utf8().substr(1)))
    report("2e70303235".hex_decode().get_string_from_utf8().substr(1), "2e626f6f6c".hex_decode().get_string_from_utf8().substr(1), false, Solution.solve_check_if_last_char_is_a_letter("2e6170".hex_decode().get_string_from_utf8().substr(1)))
    report("2e70303236".hex_decode().get_string_from_utf8().substr(1), "2e626f6f6c".hex_decode().get_string_from_utf8().substr(1), false, Solution.solve_check_if_last_char_is_a_letter("2e6666".hex_decode().get_string_from_utf8().substr(1)))
    report("2e70303237".hex_decode().get_string_from_utf8().substr(1), "2e626f6f6c".hex_decode().get_string_from_utf8().substr(1), false, Solution.solve_check_if_last_char_is_a_letter("2e6f72".hex_decode().get_string_from_utf8().substr(1)))
    report("2e70303238".hex_decode().get_string_from_utf8().substr(1), "2e626f6f6c".hex_decode().get_string_from_utf8().substr(1), false, Solution.solve_check_if_last_char_is_a_letter("2e6565".hex_decode().get_string_from_utf8().substr(1)))
    report("2e70303239".hex_decode().get_string_from_utf8().substr(1), "2e626f6f6c".hex_decode().get_string_from_utf8().substr(1), false, Solution.solve_check_if_last_char_is_a_letter("2e6a6c".hex_decode().get_string_from_utf8().substr(1)))
    report("2e70303330".hex_decode().get_string_from_utf8().substr(1), "2e626f6f6c".hex_decode().get_string_from_utf8().substr(1), false, Solution.solve_check_if_last_char_is_a_letter("2e6964".hex_decode().get_string_from_utf8().substr(1)))
    report("2e70303331".hex_decode().get_string_from_utf8().substr(1), "2e626f6f6c".hex_decode().get_string_from_utf8().substr(1), false, Solution.solve_check_if_last_char_is_a_letter("2e6974".hex_decode().get_string_from_utf8().substr(1)))
    report("2e70303332".hex_decode().get_string_from_utf8().substr(1), "2e626f6f6c".hex_decode().get_string_from_utf8().substr(1), false, Solution.solve_check_if_last_char_is_a_letter("2e743f".hex_decode().get_string_from_utf8().substr(1)))
    report("2e70303333".hex_decode().get_string_from_utf8().substr(1), "2e626f6f6c".hex_decode().get_string_from_utf8().substr(1), false, Solution.solve_check_if_last_char_is_a_letter("2e7070".hex_decode().get_string_from_utf8().substr(1)))
    quit()
