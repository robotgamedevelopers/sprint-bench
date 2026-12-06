-- canary: sprint-corpus-fc32836f-84a4-4751-bf5d-312cbd0e0260
-- moo (a Luau fork) has no standard-input reader: the input arrives as one program vararg, its bytes in lower-case hex
local hex = ...
local bytes = {}
for i = 1, #hex, 2 do bytes[#bytes + 1] = string.char(tonumber(string.sub(hex, i, i + 1), 16)) end
local input = table.concat(bytes)
-- TODO: solve the problem and print the answer
