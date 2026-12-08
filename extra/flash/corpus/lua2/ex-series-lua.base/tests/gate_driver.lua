-- canary: sprint-corpus-b28ae500-562f-488b-9dd2-aa48aa3babc7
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

local loaded, module = pcall(dofile, "series.lua")
local returns = {["slices"]={"list","string"}}
local cases = {
{"p001","slices",{"1",1}},
{"p002","slices",{"12",1}},
{"p003","slices",{"35",2}},
{"p004","slices",{"9142",2}},
{"p005","slices",{"777777",3}},
{"p006","slices",{"918493904243",5}},
{"p007","slices",{"12345",6}},
{"p008","slices",{"12345",42}},
{"p009","slices",{"12345",0}},
{"p010","slices",{"123",-1}},
{"p011","slices",{"",1}}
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
