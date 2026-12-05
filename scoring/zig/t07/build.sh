set -eu
repo="$PWD"
artifact="$repo/.trial-native"
/bin/mkdir "$artifact"
work=$(/usr/bin/mktemp -d "${TMPDIR:-/tmp}/native-build.XXXXXXXX")
trap '/bin/rm -rf "$work" "$repo/t07emit"' EXIT
/bin/mkdir "$repo/t07emit" "$work/t07shape" "$work/shape" "$work/slot"

# The runtime slot, compiled as the brief's trial contract says.
/bin/cp "$repo"/internal/codegen/zig/runtime/*.zig "$work/slot/"
cd "$work/slot"
printf '%s' "$1" > main.zig
zig build-exe main.zig -lc -O ReleaseSafe --cache-dir "$work/cache" \
    --global-cache-dir "$work/global-cache" -femit-bin="$artifact/driver"

# The emitter: the pilot unit of the checkout and a second unit of two source files.
printf '%s' "$2" > "$repo/t07emit/main.go"
printf '%s' "$3" > "$work/t07shape/Depot.schema"
printf '%s' "$6" > "$work/t07shape/Annex.schema"
cd "$repo"
# The slot hook is reached through an overlay file in its package (the checkout is not written).
printf '%s' "$7" > "$work/hook_probe.go"
printf '{"Replace":{"%s":"%s"}}' "$repo/internal/codegen/zig/zz_sprint_bench_t07_hook.go" "$work/hook_probe.go" > "$work/overlay.json"
go build -tags schema_leg_zig -overlay "$work/overlay.json" -o "$work/emit" ./t07emit
"$work/emit" -hook "$repo/tables/t07pilot" > "$artifact/hook.json"
"$work/emit" "$repo/tables/t07pilot" > "$work/shape/t07pilot.zig"
"$work/emit" "$work/t07shape" > "$work/shape/t07shape.zig"
cd "$work/shape"
printf '%s' "$4" > describe.zig
zig build-exe describe.zig -lc -O ReleaseSafe --cache-dir "$work/cache" \
    --global-cache-dir "$work/global-cache" -femit-bin="$artifact/describe"
printf '%s' "$5" > "$artifact/launch.py"
