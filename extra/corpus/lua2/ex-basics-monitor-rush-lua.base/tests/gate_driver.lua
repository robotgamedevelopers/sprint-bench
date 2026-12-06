-- canary: sprint-corpus-0dd11dce-034e-49be-93d7-d4821960011d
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

local loaded, module = pcall(dofile, "basics_monitor_rush.lua")
local returns = {["allocate_cubicles"]={"list","int"}}
local cases = {
{"p001","allocate_cubicles",{{65,1,56}}},
{"p002","allocate_cubicles",{{5,6,18,56,18,8,1}}},
{"p003","allocate_cubicles",{{}}},
{"p004","allocate_cubicles",{{5}}},
{"p005","allocate_cubicles",{{3,3,3,3,3}}},
{"p006","allocate_cubicles",{{3,1}}},
{"p007","allocate_cubicles",{{5,5,6,18,56,18,8,1,1}}},
{"p008","allocate_cubicles",{{5,6,18,56,18,8,1}}},
{"p009","allocate_cubicles",{{52,7,26,29,54,17,22,29,29,36,2,31,44,25,47,30,44,47,59,30}}},
{"p010","allocate_cubicles",{{38,21,19,2,25,62,40,50,12,8,33,47,5,37,59,30,60,4,35,63,7,53,13,24,16,6,10,11,20,18,43,46,32,9,26,36,28,44,65,45,56,15,58,49,51,3,22,39,31,52}}},
{"p011","allocate_cubicles",{{5,17,23,3,18,43,59,62,13,48,54,40,21,18,2,7,21,35,13,27,42,21,38,13,60,13,65,52,38,14,59,63,51,4,31,13,19,42,27,65,1,34,32,46,13,4,29,46,11,56}}},
{"p012","allocate_cubicles",{{21,12,54,50,51,4,9,7,4,11,33,35,42,56,4,43,42,33,64,55,55,3,5,8,53,44,3,2,49,1,23,65,29,33,47,57,65,57,22,48,30,42,64,55,3,14,55,41,60,45,56,58,13,33,39,1,42,40,44,36,28,47,6,52,65,8,17,47,54,54,4,24,41,1,23,37,65,13,30,26,48,29,28,34,55,62,58,52,28,12,15,10,45,29,19,46,11}}}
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
