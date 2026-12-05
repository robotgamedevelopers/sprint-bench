-- p02-int-bits line driver (tools/line_bridge.py protocol). The tokens arrive
-- as script arguments (moo driver.moo -a TOKENS...). The slot module
-- slot_p02-int-bits.moo supplies decode/encode; this file only parses tokens
-- and formats the one reply line. Any transport fault raises, so moo exits
-- nonzero and the case fails.
local function die()
	error("transport", 0)
end

-- The solver was called and failed: it raised an error, or returned a shape the contract
-- never allows. A completed observation: the one reply the scorer reads as a named
-- mismatch (tools/compare_cases.py SOLVER_FAULTS), never a missing reply. The caller
-- returns right after it.
local function solver_fault(kind)
	print("refuse solver_" .. kind)
end

local function hexv(c)
	if c >= 48 and c <= 57 then
		return c - 48
	end
	if c >= 97 and c <= 102 then
		return c - 87
	end
	return nil
end

local function unhex(tok)
	if tok == "-" then
		return ""
	end
	if #tok == 0 or #tok % 2 ~= 0 then
		die()
	end
	local out = {}
	for i = 1, #tok, 2 do
		local a = hexv(string.byte(tok, i))
		local b = hexv(string.byte(tok, i + 1))
		if not a or not b then
			die()
		end
		out[#out + 1] = string.char(a * 16 + b)
	end
	return table.concat(out)
end

local function tohex(s)
	if s == "" then
		return "-"
	end
	local out = {}
	for i = 1, #s do
		out[i] = string.format("%02x", string.byte(s, i))
	end
	return table.concat(out)
end

local function split(tok)
	local out = {}
	for part in string.gmatch(tok .. ",", "([^,]*),") do
		out[#out + 1] = part
	end
	return out
end

local function is_dec(s)
	return type(s) == "string" and (s == "0" or string.match(s, "^[1-9]%d*$") ~= nil)
end

local nargs = select("#", ...)
if nargs ~= 3 then
	die()
end
local op, wtok, data = ...
local widths = {}
for i, w in ipairs(split(wtok)) do
	if not is_dec(w) or #w > 2 then
		die()
	end
	local n = tonumber(w)
	if n < 1 or n > 64 then
		die()
	end
	widths[i] = n
end
if #widths == 0 then
	die()
end

local loaded, mod = pcall(require, "./slot_p02-int-bits")
if not loaded or type(mod) ~= "table" or type(mod.encode) ~= "function" or type(mod.decode) ~= "function" then
	die()
end

if op == "decode" then
	local raw = unhex(data)
	local ok, a, b = pcall(mod.decode, widths, raw)
	if not ok then
		solver_fault("exception")
		return
	end
	if (a == "past_end" or a == "trailing_data" or a == "nonzero_padding") and b == nil then
		print("refuse " .. a)
		return
	end
	if type(a) ~= "table" or #a ~= #widths then
		solver_fault("wrong_shape")
		return
	end
	for i = 1, #a do
		if not is_dec(a[i]) then
			solver_fault("wrong_shape")
			return
		end
	end
	print("ok " .. table.concat(a, " "))
	return
end

if op == "encode" then
	local values = split(data)
	if #values ~= #widths then
		die()
	end
	local ok, a, b = pcall(mod.encode, widths, values)
	if not ok then
		solver_fault("exception")
		return
	end
	if a == "invalid_value" and b == nil then
		print("refuse invalid_value")
		return
	end
	if type(a) ~= "string" or type(b) ~= "number" or b ~= math.floor(b) or b < 0 or #a ~= (b + 7) // 8 then
		solver_fault("wrong_shape")
		return
	end
	print(string.format("ok %d %s", b, tohex(a)))
	return
end
die()
