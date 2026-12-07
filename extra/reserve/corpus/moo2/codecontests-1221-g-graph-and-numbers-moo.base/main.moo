-- canary: sprint-corpus-c126f8a2-0354-465d-99bf-25e9054c1fbe
-- moo (a Luau fork) has no standard-input reader: the input arrives as one program vararg, its bytes in lower-case hex
local hex = ...
local bytes = {}
for i = 1, #hex, 2 do bytes[#bytes + 1] = string.char(tonumber(string.sub(hex, i, i + 1), 16)) end
local input = table.concat(bytes)
-- TODO: solve the problem and print the answer
