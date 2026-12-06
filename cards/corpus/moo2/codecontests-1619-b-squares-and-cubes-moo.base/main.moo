-- canary: sprint-corpus-5d70fa1d-3501-4a09-9606-bfbcbe1d5480
-- moo (a Luau fork) has no standard-input reader: the input arrives as one argument, its bytes in lower-case hex
local hex = ...
local bytes = {}
for i = 1, #hex, 2 do bytes[#bytes + 1] = string.char(tonumber(string.sub(hex, i, i + 1), 16)) end
local input = table.concat(bytes)
-- TODO: solve the problem and print the answer
