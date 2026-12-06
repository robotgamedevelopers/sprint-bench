-- canary: sprint-corpus-0aa2d91f-923f-45ee-93df-9bce9fb79e52
-- moo (a Luau fork) has no standard-input reader: the input arrives as one program vararg, its bytes in lower-case hex
local hex = ...
local bytes = {}
for i = 1, #hex, 2 do bytes[#bytes + 1] = string.char(tonumber(string.sub(hex, i, i + 1), 16)) end
local input = table.concat(bytes)
-- TODO: solve the problem and print the answer
