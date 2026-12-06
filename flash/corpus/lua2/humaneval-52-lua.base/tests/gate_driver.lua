-- canary: sprint-corpus-68615355-6055-4eb9-9fc2-17dc997cd9fb
local null = require("tests.fn_null")
local output = io.stdout
io.output(io.stderr)
print = function(...)
    local parts = {}
    for i = 1, select("#", ...) do parts[i] = tostring(select(i, ...)) end
    io.stderr:write(table.concat(parts, "\t"), "\n")
end

local function json_string(s)
    assert(type(s) == "string" and utf8.len(s), "expected UTF-8 string")
    return '"' .. s:gsub('[%z\1-\31\\"]', function(c)
        return ("\\u%04x"):format(c:byte())
    end) .. '"'
end

local function encode(t, v)
    if t == "bool" then
        assert(type(v) == "boolean", "expected boolean")
        return tostring(v)
    elseif t == "string" then
        return json_string(v)
    elseif t == "int" then
        assert(math.type(v) == "integer", "expected Lua integer")
        return tostring(v)
    elseif t == "float" then
        assert(type(v) == "number" and v == v and math.abs(v) ~= math.huge, "expected finite number")
        return ("%.17g"):format(v)
    end

    local kind = t[1]
    if kind == "optional" then
        if v == nil or rawequal(v, null) then return "null" end
        return encode(t[2], v)
    end
    assert(type(v) == "table" and not rawequal(v, null), "expected table")
    local encoded = {}
    if kind == "map" then
        local keys = {}
        for k in next, v do
            assert(type(k) == "string", "expected string key")
            keys[#keys + 1] = k
        end
        table.sort(keys)
        for i, k in ipairs(keys) do encoded[i] = json_string(k) .. ":" .. encode(t[2], rawget(v, k)) end
        return "{" .. table.concat(encoded, ",") .. "}"
    end

    local count = 0
    for k in next, v do
        assert(math.type(k) == "integer" and k >= 1, "expected sequence index")
        count = count + 1
    end
    if kind == "tuple" then assert(count == #t - 1, "wrong tuple length") end
    for i = 1, count do
        local item = rawget(v, i)
        assert(item ~= nil, "sequence contains holes")
        encoded[i] = encode(kind == "tuple" and t[i + 1] or t[2], item)
    end
    return "[" .. table.concat(encoded, ",") .. "]"
end

local loaded, module = pcall(dofile, "52.lua")
local returns = {["below_threshold"]="bool"}
local cases = {
{"p000","below_threshold",{{1,2,4,10},100}},
{"p001","below_threshold",{{1,20,4,10},5}},
{"p002","below_threshold",{{1,20,4,10},21}},
{"p003","below_threshold",{{1,20,4,10},22}},
{"p004","below_threshold",{{1,8,4,10},11}},
{"p005","below_threshold",{{1,8,4,10},10}},
{"p006","below_threshold",{{},5}},
{"p007","below_threshold",{{},0}},
{"p008","below_threshold",{{},1}},
{"p009","below_threshold",{{},-1}},
{"p010","below_threshold",{{},-2}},
{"p011","below_threshold",{{4},5}},
{"p012","below_threshold",{{},999}},
{"p013","below_threshold",{{5},5}},
{"p014","below_threshold",{{},1000}},
{"p015","below_threshold",{{},1001}},
{"p016","below_threshold",{{},2000}},
{"p017","below_threshold",{{10},5}},
{"p018","below_threshold",{{1,3,4},4}},
{"p019","below_threshold",{{1,5,7},10}},
{"p020","below_threshold",{{1,3,4},2}},
{"p021","below_threshold",{{3,5,7},11}},
{"p022","below_threshold",{{},7000000}},
{"p023","below_threshold",{{5,5,5},5}},
{"p024","below_threshold",{{0,0,0,0},1}},
{"p025","below_threshold",{{1,3,7,5},8}},
{"p026","below_threshold",{{-2,-4},-4}},
{"p027","below_threshold",{{1,3,7,5},9}},
{"p028","below_threshold",{{-2,-4},-5}},
{"p029","below_threshold",{{-3,-2,4},8}}
}
for _, case in ipairs(cases) do
    local id, name, args = case[1], case[2], case[3]
    local result, why
    local ok, msg = pcall(function()
        assert(loaded and type(module) == "table", "could not load module table")
        local n = #args
        for i = 1, n do if rawequal(args[i], null) then args[i] = nil end end
        result, why = module[name](table.unpack(args, 1, n))
        if result == nil and type(why) == "string" then return '{"e":1}' end
        assert(why == nil, "unexpected second return value")
        return '{"v":' .. encode(returns[name], result) .. '}'
    end)
    if not ok then msg = '{"x":"module load, call or result type error"}' end
    output:write("@@case ", id, " ", msg, "\n")
end
