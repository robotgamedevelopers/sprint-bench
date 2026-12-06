-- canary: sprint-corpus-8112d90b-691b-45c1-9f69-4ad244153608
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

local loaded, module = pcall(dofile, "35.lua")
local returns = {["max_element"]="int"}
local cases = {
{"p000","max_element",{{1,2,3}}},
{"p001","max_element",{{5,3,-5,2,-3,3,9,0,124,1,-10}}},
{"p002","max_element",{{99}}},
{"p003","max_element",{{0,1}}},
{"p004","max_element",{{100}}},
{"p005","max_element",{{101}}},
{"p006","max_element",{{1,1,1}}},
{"p007","max_element",{{0,1,0}}},
{"p008","max_element",{{0,0,0,0}}},
{"p009","max_element",{{1,1,1,1}}},
{"p010","max_element",{{-2,-3,0}}},
{"p011","max_element",{{2,2,2,2}}},
{"p012","max_element",{{1,-1000}}},
{"p013","max_element",{{49,100}}},
{"p014","max_element",{{100,100}}},
{"p015","max_element",{{-1,-4,-5}}},
{"p016","max_element",{{2,2,2,2,2}}},
{"p017","max_element",{{-1000}}},
{"p018","max_element",{{3,2,2,2,5}}},
{"p019","max_element",{{-1001}}},
{"p020","max_element",{{8,7,6,5,4,3}}},
{"p021","max_element",{{2,2,2,1,2,2}}},
{"p022","max_element",{{8,6,6,4,6,3}}},
{"p023","max_element",{{2,2,2,2,2,2}}},
{"p024","max_element",{{2,1,3,2,2,2}}},
{"p025","max_element",{{3,2,2,2,2,2}}}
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
