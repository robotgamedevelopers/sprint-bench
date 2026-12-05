"""Run the public generator and Godot API for a bounded blob-table declaration."""
import json

UNIT = r'''
import json, os, re
from pathlib import Path

req = json.loads(Path(os.environ["SPRINT_BENCH_REQUEST"]).read_bytes())
if req["op"] == "generated":
    table = req["params"]["table"]
    fields = req["params"]["fields"]
    if not re.fullmatch(r"[A-Z][A-Za-z0-9]{0,30}", table):
        raise ValueError("invalid type name")
    if not isinstance(fields, list) or not 1 <= len(fields) <= 8:
        raise ValueError("invalid field count")
    seen = set()
    for name, kind in fields:
        if not re.fullmatch(r"[a-z][a-z0-9_]{0,30}",name) or name in seen or kind not in ("*bytes","*string","uint32"):
            raise ValueError("invalid field")
        seen.add(name)
    path = Path("unit")
    path.mkdir()
    (path / "Blob.schema").write_text("package trial\n\ntable " + table + " {\n" + "".join("  %s %s\n" % tuple(f) for f in fields) + "}\n")
    gd = Path("generated.gd").read_text()
    Path("observe.gd").write_text(gd.replace("PUBLIC_ROOT", table))
'''

GENERATED = '''extends SceneTree
const Unit = preload("res://trialTables.gd")

func _init() -> void:
    run()
    quit()

func run() -> void:
    var req = JSON.parse_string(FileAccess.get_file_as_string(OS.get_environment("SPRINT_BENCH_REQUEST")))
    if req.input.has("donor"):
        var receiver = Unit.NewPUBLIC_ROOT()
        if not req.input.fresh:
            var loaded = Unit.LoadPUBLIC_ROOT(str(req.input.bytes).hex_decode())
            if not loaded.is_ok():
                print(JSON.stringify({"ok":false,"reason":loaded.reason}))
                return
            receiver = loaded.value
        var donor = Unit.LoadPUBLIC_ROOT(str(req.input.donor).hex_decode())
        if not donor.is_ok():
            print(JSON.stringify({"ok":false,"reason":donor.reason}))
            return
        var stamp_member = Unit.PUBLIC_ROOTDescriptor.fields[0].member
        var blob_member = Unit.PUBLIC_ROOTDescriptor.fields[1].member
        receiver.set(stamp_member, int(req.input.new_stamp))
        receiver.set(blob_member, donor.value.get(blob_member))
        var written = Unit.SavePUBLIC_ROOT(receiver)
        if not written.is_ok():
            print(JSON.stringify({"ok":false,"reason":written.reason}))
            return
        print(JSON.stringify({"ok":true,"value":{"bytes":written.value.hex_encode()}}))
        return
    if req.input.has("observe"):
        var loaded = Unit.LoadPUBLIC_ROOT(str(req.input.bytes).hex_decode())
        if not loaded.is_ok():
            print(JSON.stringify({"ok":false,"reason":loaded.reason}))
            return
        var field = str(req.input.observe)
        var member = Unit.PUBLIC_ROOTDescriptor.fields[0].member
        var value = loaded.value.get(member)
        var stamp = Unit.PUBLIC_ROOTDescriptor.fields[1].member
        var kind = str(req.params.fields[0][1])
        if value != null:
            if kind == "*bytes" and value is PackedByteArray:
                value = Marshalls.raw_to_base64(value) if not value.is_empty() else ""
            elif not (kind == "*string" and value is String):
                value = preload("res://slot_t05-table-blobs.gd").surface("blob_content", [kind, value])
        print(JSON.stringify({"ok":true,"value":{"stamp":loaded.value.get(stamp),"blob":value}}))
        return
    var fresh = Unit.SavePUBLIC_ROOT(Unit.NewPUBLIC_ROOT())
    if not fresh.is_ok():
        print(JSON.stringify({"ok":false,"stage":"fresh-save"}))
        return
    var loaded = Unit.LoadPUBLIC_ROOT(str(req.input.bytes).hex_decode())
    if not loaded.is_ok():
        print(JSON.stringify({"ok":false,"stage":"load"}))
        return
    var saved = Unit.SavePUBLIC_ROOT(loaded.value)
    if not saved.is_ok():
        print(JSON.stringify({"ok":false,"stage":"save"}))
        return
    print(JSON.stringify({"ok":true,"value":{"fresh":fresh.value.hex_encode(),"loaded":saved.value.hex_encode()}}))
'''


def recipe(build, surface, godot):
    build += """/bin/cp internal/codegen/gdscript/runtime/*.gd .trial-gd/
printf '%s' "$1" > .trial-gd/main.gd
printf '%s' "$2" > .trial-gd/unit.py
printf '%s' "$3" > .trial-gd/generated.gd
CGO_ENABLED=0 GOTOOLCHAIN=local GOPROXY=off go build -tags schema_leg_gdscript -o .trial-gd/generator ./cmd/schema
"""
    launch = """set -eu
cd .trial-gd
/usr/bin/python3 -I unit.py
if [ -d unit ]; then
    ./generator generate --lang gdscript --out emitted unit >&2
    /bin/cp observe.gd emitted/main.gd
    /bin/cp project.godot emitted/
    cd emitted
fi
""" + godot
    return ["/bin/sh","-c",build,"gd-build",surface,UNIT,GENERATED], ["/bin/sh","-c",launch]
