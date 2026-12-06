-- canary: sprint-corpus-b5e2a2d2-531e-4df9-98a4-db1fc124cadc
local solution = require("../solution")

local function jsonString(s)
    assert(type(s) == "string" and utf8.len(s) ~= nil, "expected UTF-8 string")
    return '"' .. string.gsub(s, '[%c\\"]', function(c)
        return string.format("\\u%04x", string.byte(c))
    end) .. '"'
end

local function integer(v)
    if type(v) == "number" then
        assert(v % 1 == 0, "expected integer")
        return string.format("%d", v)
    end
    assert(type(v) == "string" and string.match(v, "^%-?[1-9]%d*$"), "expected integer")
    local neg = string.sub(v, 1, 1) == "-"
    local digits = if neg then string.sub(v, 2) else v
    local limit = if neg then "9223372036854775808" else "9223372036854775807"
    assert(#digits < #limit or (#digits == #limit and digits <= limit), "integer outside i64")
    local native = "140737488355327"
    assert(#digits > #native or (#digits == #native and digits > native), "use a native number")
    return v
end

local function result(t, v)
    if t == "int" then return integer(v) end
    if t == "bool" then
        assert(type(v) == "boolean", "expected boolean")
        return if v then "true" else "false"
    end
    if t == "string" then return jsonString(v) end
    assert(type(v) == "table", "expected table")
    local kind, parts = t[1], {}
    if kind == "optional" then
        for k in pairs(v) do assert(k == "value", "unexpected optional member") end
        return if v.value == nil then "null" else result(t[2], v.value)
    elseif kind == "map" then
        for k, val in pairs(v) do
            table.insert(parts, jsonString(k) .. ":" .. result(t[2], val))
        end
        table.sort(parts)
        return "{" .. table.concat(parts, ",") .. "}"
    elseif kind == "tuple" then
        for i = 2, #t do
            parts[i - 1] = result(t[i], v["v" .. (i - 1)])
        end
        local count = 0
        for _ in pairs(v) do count += 1 end
        assert(count == #parts, "unexpected tuple member")
    else
        local n = #v
        for k in pairs(v) do
            assert(type(k) == "number" and k % 1 == 0 and k >= 1 and k <= n, "expected dense list")
        end
        for i = 1, n do parts[i] = result(t[2], v[i]) end
    end
    return "[" .. table.concat(parts, ",") .. "]"
end

local function observe(id, t, invoke)
    local ok, value = pcall(invoke)
    local payload
    if ok then
        local valid, encoded = pcall(result, t, value)
        payload = if valid then '{"v":' .. encoded .. '}' else '{"x":"invalid result type"}'
    elseif value == "card-domain-error" then
        payload = '{"e":1}'
    else
        payload = '{"x":"Moo function raised an unexpected error"}'
    end
    print("@@case " .. id .. " " .. payload)
end

observe("p001", {"list","int"}, function() return solution["allocate_cubicles"]({65,1,56}) end)
observe("p002", {"list","int"}, function() return solution["allocate_cubicles"]({5,6,18,56,18,8,1}) end)
observe("p003", {"list","int"}, function() return solution["allocate_cubicles"]({}) end)
observe("p004", {"list","int"}, function() return solution["allocate_cubicles"]({5}) end)
observe("p005", {"list","int"}, function() return solution["allocate_cubicles"]({3,3,3,3,3}) end)
observe("p006", {"list","int"}, function() return solution["allocate_cubicles"]({3,1}) end)
observe("p007", {"list","int"}, function() return solution["allocate_cubicles"]({5,5,6,18,56,18,8,1,1}) end)
observe("p008", {"list","int"}, function() return solution["allocate_cubicles"]({5,6,18,56,18,8,1}) end)
observe("p009", {"list","int"}, function() return solution["allocate_cubicles"]({52,7,26,29,54,17,22,29,29,36,2,31,44,25,47,30,44,47,59,30}) end)
observe("p010", {"list","int"}, function() return solution["allocate_cubicles"]({38,21,19,2,25,62,40,50,12,8,33,47,5,37,59,30,60,4,35,63,7,53,13,24,16,6,10,11,20,18,43,46,32,9,26,36,28,44,65,45,56,15,58,49,51,3,22,39,31,52}) end)
observe("p011", {"list","int"}, function() return solution["allocate_cubicles"]({5,17,23,3,18,43,59,62,13,48,54,40,21,18,2,7,21,35,13,27,42,21,38,13,60,13,65,52,38,14,59,63,51,4,31,13,19,42,27,65,1,34,32,46,13,4,29,46,11,56}) end)
observe("p012", {"list","int"}, function() return solution["allocate_cubicles"]({21,12,54,50,51,4,9,7,4,11,33,35,42,56,4,43,42,33,64,55,55,3,5,8,53,44,3,2,49,1,23,65,29,33,47,57,65,57,22,48,30,42,64,55,3,14,55,41,60,45,56,58,13,33,39,1,42,40,44,36,28,47,6,52,65,8,17,47,54,54,4,24,41,1,23,37,65,13,30,26,48,29,28,34,55,62,58,52,28,12,15,10,45,29,19,46,11}) end)
