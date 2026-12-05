-- Shared prelude of the lua2 bridged drivers (tools/line_bridge.py protocol):
-- arg[1] is the candidate slot file, arg[2..] are the bridge's tokens.
local function fail()
  os.exit(1)
end

local function say(line)
  io.write(line, "\n")
  io.flush()
end

local function refuse(reason)
  say("refuse " .. reason)
end

local function unhex(tok)
  if tok == "-" then return "" end
  if type(tok) ~= "string" or #tok == 0 or #tok % 2 ~= 0 or not tok:match("^[0-9a-f]+$") then fail() end
  return (tok:gsub("..", function(h) return string.char(tonumber(h, 16)) end))
end

local function hexok(s)
  return type(s) == "string" and #s % 2 == 0 and (s == "" or s:match("^[0-9a-f]+$") ~= nil)
end

local function hexarg(s)
  if s == "" then return "-" end
  return s
end

local function tohex(s)
  return (s:gsub(".", function(c) return string.format("%02x", c:byte()) end))
end

-- A value token: decimal digits (leading zeros allowed) are that number, carried as
-- the Lua integer with the same 64 bits; nil for any other text (empty, a sign,
-- letters) and for a number above 2^64-1. The candidate takes Lua integers, so a
-- negative text cannot reach it without aliasing an unsigned value at or above
-- 2^63: the driver answers those values itself.
local function parse_u64(tok)
  if type(tok) ~= "string" or not tok:match("^[0-9]+$") then return nil end
  tok = tok:gsub("^0+", "")
  if tok == "" then return 0 end
  if #tok > 20 or (#tok == 20 and tok > "18446744073709551615") then return nil end
  local acc = 0
  for i = 1, #tok do acc = acc * 10 + (tok:byte(i) - 48) end
  return acc
end

local function u64str(v)
  if v >= 0 then return string.format("%d", v) end
  local q = (v >> 1) // 5
  return string.format("%d%d", q, v - q * 10)
end

local function isint(v) return math.type(v) == "integer" end

-- The candidate's chunk: a load error or an error raised while it runs is the
-- candidate's own Lua error (nil when it raised).
local function load_candidate()
  local env = setmetatable({}, { __index = _G })
  local chunk = loadfile(arg[1], "t", env)
  if not chunk then return nil end
  if not pcall(chunk) then return nil end
  return env
end

-- A completed reply that is no record the bridge accepts: graded as a wrong answer.
local function malformed()
  say("malformed")
end

-- p02-int-bits:
--   decode WIDTHS HEX          -> p02_decode(widths, raw)    -> "ok", {v1..vn} | "past_end" | "nonzero_padding" | "trailing_data" | "invalid_value"
--   encode WIDTHS V1,...,Vk    -> p02_encode(widths, values) -> "ok", hex, bits | "invalid_value"
-- Every width the request names reaches the candidate (0 and 65 included), and so
-- does a value list whose count differs from the field count. A Lua error raised by
-- the candidate (loading its file or in either call, a missing function included)
-- is answered "raise"; any other reply outside the contract is a malformed reply.
local function main()
  if #arg ~= 4 then fail() end
  local op, wtok, data = arg[2], arg[3], arg[4]
  local widths = {}
  for w in (wtok .. ","):gmatch("([^,]*),") do
    if not w:match("^[0-9]+$") or #w > 4 then fail() end
    widths[#widths + 1] = math.tointeger(tonumber(w))
  end
  if #widths == 0 or (op ~= "decode" and op ~= "encode") then fail() end
  local raw, values
  if op == "decode" then
    raw = unhex(data)
  else
    values = {}
    for v in (data .. ","):gmatch("([^,]*),") do
      local x = parse_u64(v)
      if x == nil then return refuse("invalid_value") end
      values[#values + 1] = x
    end
  end
  local env = load_candidate()
  if env == nil then return say("raise") end
  if op == "decode" then
    local r = table.pack(pcall(env.p02_decode, widths, raw))
    if not r[1] then return say("raise") end
    local kind, got = r[2], r[3]
    if kind == "past_end" or kind == "nonzero_padding" or kind == "trailing_data" or kind == "invalid_value" then
      return refuse(kind)
    end
    if kind ~= "ok" or type(got) ~= "table" or #got ~= #widths then return malformed() end
    local out = {}
    for i = 1, #widths do
      if not isint(got[i]) then return malformed() end
      out[i] = u64str(got[i])
    end
    return say("ok " .. table.concat(out, " "))
  end
  local r = table.pack(pcall(env.p02_encode, widths, values))
  if not r[1] then return say("raise") end
  local kind, hex, bits = r[2], r[3], r[4]
  if kind == "invalid_value" then return refuse("invalid_value") end
  if kind ~= "ok" or not hexok(hex) or not isint(bits) or bits < 0 then return malformed() end
  return say("ok " .. bits .. " " .. hexarg(hex))
end

main()
