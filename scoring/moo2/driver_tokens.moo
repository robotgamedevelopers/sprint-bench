-- The trusted line bridge supplies the individual words as script arguments.
-- Preserve the exact spelling of wide integers, hex and empty fields.
local slot = require("./candidate_slot")
if type(slot) ~= "table" or type(slot.run) ~= "function" then
	error("missing run(tokens)", 0)
end

-- A solver that raised, or replied with anything but one nonempty printable ASCII string,
-- was called: a completed observation, a named mismatch (tools/compare_cases.py
-- SOLVER_FAULTS), never a missing reply.
local function reply_of(ok, ...)
	if not ok then
		return "refuse solver_exception"
	end
	if select("#", ...) ~= 1 then
		return "refuse solver_wrong_shape"
	end
	local reply = ...
	if type(reply) ~= "string" or #reply == 0 then
		return "refuse solver_wrong_shape"
	end
	for i = 1, #reply do
		local ch = string.byte(reply, i)
		if ch < 32 or ch > 126 then
			return "refuse solver_wrong_shape"
		end
	end
	return reply
end

print(reply_of(pcall(slot.run, {...})))
