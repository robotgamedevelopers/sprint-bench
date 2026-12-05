-- canary: sprint-corpus-1bbca152-b2f3-47d9-9144-9331acc027b6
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

observe("p000", "int", function() return solution["count_nums"]({}) end)
observe("p001", "int", function() return solution["count_nums"]({-1,-2,0}) end)
observe("p002", "int", function() return solution["count_nums"]({1,1,2,-2,3,4,5}) end)
observe("p003", "int", function() return solution["count_nums"]({1,6,9,-6,0,1,5}) end)
observe("p004", "int", function() return solution["count_nums"]({1,100,98,-7,1,-1}) end)
observe("p005", "int", function() return solution["count_nums"]({12,23,34,-45,-56,0}) end)
observe("p006", "int", function() return solution["count_nums"]({0,1}) end)
observe("p007", "int", function() return solution["count_nums"]({1}) end)
observe("p008", "int", function() return solution["count_nums"]({0}) end)
observe("p009", "int", function() return solution["count_nums"]({-7}) end)
observe("p010", "int", function() return solution["count_nums"]({42}) end)
observe("p011", "int", function() return solution["count_nums"]({0,0}) end)
observe("p012", "int", function() return solution["count_nums"]({-30}) end)
observe("p013", "int", function() return solution["count_nums"]({-2,0}) end)
observe("p014", "int", function() return solution["count_nums"]({0,0,0}) end)
observe("p015", "int", function() return solution["count_nums"]({0,666}) end)
observe("p016", "int", function() return solution["count_nums"]({-1,0,1}) end)
observe("p017", "int", function() return solution["count_nums"]({0,0,0,0}) end)
observe("p018", "int", function() return solution["count_nums"]({0,1,-1,0}) end)
observe("p019", "int", function() return solution["count_nums"]({-1,0,1,-1}) end)
observe("p020", "int", function() return solution["count_nums"]({0,0,0,0,0}) end)
observe("p021", "int", function() return solution["count_nums"]({0,-1,-20,30}) end)
observe("p022", "int", function() return solution["count_nums"]({-1,0,1,-1,0}) end)
observe("p023", "int", function() return solution["count_nums"]({99,-250,375}) end)
observe("p024", "int", function() return solution["count_nums"]({0,0,0,0,0,0}) end)
observe("p025", "int", function() return solution["count_nums"]({123,-456,789}) end)
observe("p026", "int", function() return solution["count_nums"]({100,-250,375}) end)
observe("p027", "int", function() return solution["count_nums"]({303,-404,-606}) end)
observe("p028", "int", function() return solution["count_nums"]({999,666,-5555}) end)
observe("p029", "int", function() return solution["count_nums"]({0,0,0,0,0,0,0}) end)
observe("p030", "int", function() return solution["count_nums"]({-10,-20,-30,-40}) end)
observe("p031", "int", function() return solution["count_nums"]({-1,303,1,-1,0,1}) end)
