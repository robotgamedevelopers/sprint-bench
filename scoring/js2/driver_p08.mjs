// Trial driver for js2 p08-packet-structs-unions: speaks tools/line_bridge.py's token line
// over the candidate's public p08Run call surface.
// Usage: node driver.mjs <slot_p08-packet-structs-unions.mjs> <tokens...>
import { pathToFileURL } from "node:url";
import { readFileSync, writeSync } from "node:fs";

function fail() {
  process.exit(1);
}

// The solver was called and failed: it threw, or returned a shape the contract never
// allows. That is a completed observation, one reply the scorer reads as a named
// mismatch (tools/compare_cases.py SOLVER_FAULTS), never a missing reply.
function solverFault(kind) {
  writeSync(1, "refuse solver_" + kind + "\n");
  process.exit(0);
}

const args = process.argv.slice(2);
if (args.length < 1) fail();
const [slotPath, ...tokens] = args;

let line;
try {
  line = readFileSync(0, "utf8").replace(/\n$/, "");
} catch {
  fail();
}
if (line !== tokens.join(" ")) fail();

let mod;
try {
  mod = await import(pathToFileURL(slotPath).href);
} catch {
  fail();
}

if (typeof mod.p08Run !== "function") fail();
let reply;
try {
  reply = mod.p08Run(tokens);
} catch {
  solverFault("exception");
}
if (typeof reply !== "string" || reply.includes("\n") || reply.includes("\r")) solverFault("wrong_shape");
process.stdout.write(reply + "\n");
