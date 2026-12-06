-- canary: sprint-corpus-06dd2e3e-ad30-46ca-9c45-1a70c45099eb
-- moo (a Luau fork) has no standard-input reader: the input arrives as one argument, its bytes in lower-case hex
local hex = ...
local bytes = {}
for i = 1, #hex, 2 do bytes[#bytes + 1] = string.char(tonumber(string.sub(hex, i, i + 1), 16)) end
local input = table.concat(bytes)
-- TODO: solve the problem and print the answer
