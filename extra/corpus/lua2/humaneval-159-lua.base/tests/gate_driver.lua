-- canary: sprint-corpus-0e13620e-7d1e-4579-9fdb-c7b3f2b20fcc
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

local loaded, module = pcall(dofile, "159.lua")
local returns = {["eat"]={"list","int"}}
local cases = {
{"p000","eat",{5,6,10}},
{"p001","eat",{4,8,9}},
{"p002","eat",{1,10,10}},
{"p003","eat",{2,11,5}},
{"p004","eat",{4,5,7}},
{"p005","eat",{4,5,1}},
{"p006","eat",{0,0,0}},
{"p007","eat",{5,0,5}},
{"p008","eat",{2,2,2}},
{"p009","eat",{0,0,5}},
{"p010","eat",{0,0,1}},
{"p011","eat",{1,0,1}},
{"p012","eat",{6,0,6}},
{"p013","eat",{0,4,0}},
{"p014","eat",{0,5,1}},
{"p015","eat",{3,9,4}},
{"p016","eat",{4,5,5}},
{"p017","eat",{0,1,1}},
{"p018","eat",{9,0,7}},
{"p019","eat",{1,9,0}},
{"p020","eat",{0,6,7}},
{"p021","eat",{0,7,7}},
{"p022","eat",{0,5,5}},
{"p023","eat",{6,1,7}},
{"p024","eat",{2,3,1}},
{"p025","eat",{0,10,5}},
{"p026","eat",{1,10,5}},
{"p027","eat",{5,6,6}},
{"p028","eat",{5,5,5}},
{"p029","eat",{7,7,6}}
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
