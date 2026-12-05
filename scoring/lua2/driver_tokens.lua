-- The bridge supplies the same ASCII token line on stdin and in argv.
-- The slot defines the global run(tokens) and returns one ASCII reply string.
local tokens = {table.unpack(arg, 2)}
if io.read("*a") ~= table.concat(tokens, " ") .. "\n" then os.exit(1) end

local slot = setmetatable({}, {__index = _G})
assert(loadfile(arg[1], "t", slot))()
-- A solver that raised, or replied with something other than one ASCII line, was called:
-- a completed observation, a named mismatch (tools/compare_cases.py SOLVER_FAULTS).
local run = assert(rawget(slot, "run"))
local ok, reply = pcall(run, tokens)
if not ok then
  reply = "refuse solver_exception"
elseif type(reply) ~= "string" or reply:find("[\r\n\128-\255]") then
  reply = "refuse solver_wrong_shape"
end
io.write(reply, "\n")
