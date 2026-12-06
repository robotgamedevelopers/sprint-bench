// canary: sprint-corpus-f83dd7ca-861b-4d40-91e3-b48ab6b06efa
'use strict';
// Keep console logs outside the raw-result stream, including during module initialization.
const report = process.stdout.write.bind(process.stdout);
process.stdout.write = process.stderr.write.bind(process.stderr);

function normalize(t, value) {
    if (t === 'int' && typeof value === 'bigint' && BigInt.asIntN(64, value) === value)
        return JSON.rawJSON(value.toString());
    if (t === 'float' && typeof value === 'number' && Number.isFinite(value)) {
        const token = Object.is(value, -0) ? '-0' : String(value);
        return JSON.rawJSON(/^-?\d+$/.test(token) ? token + '.0' : token);
    }
    if ((t === 'bool' && typeof value === 'boolean') ||
        (t === 'string' && typeof value === 'string')) return value;
    if (t[0] === 'optional') return value === null ? null : normalize(t[1], value);
    if (t[0] === 'map' && value instanceof Map) {
        const result = Object.create(null);
        for (const [key, item] of value) {
            if (typeof key !== 'string') throw new TypeError('map key must be a string');
            result[key] = normalize(t[1], item);
        }
        return result;
    }
    if (t[0] === 'tuple' && Array.isArray(value) && value.length === t.length - 1)
        return Array.from(value, (item, i) => normalize(t[i + 1], item));
    if ((t[0] === 'list' && Array.isArray(value)) || (t[0] === 'set' && value instanceof Set))
        return Array.from(value, item => normalize(t[1], item));
    throw new TypeError('result does not match ' + JSON.stringify(t));
}

function run(cases) {
    let solution, loadError;
    try { solution = require('../solution.js'); }
    catch (e) { loadError = String(e); }
    for (const [id, fn, type, args] of cases) {
        let record;
        if (!solution || !Object.hasOwn(solution, fn) || typeof solution[fn] !== 'function') {
            record = {x: loadError || 'missing function: ' + fn};
        } else {
            let value;
            try { value = solution[fn](...args); }
            catch (e) { record = e instanceof RangeError ? {e: 1} : {x: String(e)}; }
            if (!record) {
                try { record = {v: normalize(type, value)}; }
                catch (e) { record = {x: String(e)}; }
            }
        }
        report('@@case ' + id + ' ' + JSON.stringify(record) + '\n');
    }
}

run([
    ["p000", "toggle_string", "string", ["Python"]],
    ["p001", "toggle_string", "string", ["Pangram"]],
    ["p002", "toggle_string", "string", ["LIttLE"]],
    ["p003", "toggle_string", "string", [""]],
    ["p004", "toggle_string", "string", ["vE"]],
    ["p005", "toggle_string", "string", ["uSB"]],
    ["p006", "toggle_string", "string", ["BuSB"]],
    ["p007", "toggle_string", "string", ["uBSBB"]],
    ["p008", "toggle_string", "string", ["JuPAx"]],
    ["p009", "toggle_string", "string", ["uBSBBB"]],
    ["p010", "toggle_string", "string", ["BaeeBa"]],
    ["p011", "toggle_string", "string", ["EzeJQlRM"]],
    ["p012", "toggle_string", "string", ["BuBSBBBB"]],
    ["p013", "toggle_string", "string", ["BeeBaaOMF"]],
    ["p014", "toggle_string", "string", ["ABCDEFGHIJKLTMNOYZ"]],
    ["p015", "toggle_string", "string", ["ABCDEFGHIJKLMSTUXYZ"]],
    ["p016", "toggle_string", "string", ["ABCDEFGHIJKLMSTUVWXYZ"]],
    ["p017", "toggle_string", "string", ["ABCDEFGHIJKLMNOPGQRYZ"]],
    ["p018", "toggle_string", "string", ["ABCDEFGHIJKLMNOPQRSTUV"]],
    ["p019", "toggle_string", "string", ["ABCDEFGHIJKLMNOPQRSTUVWXYZ"]],
    ["p020", "toggle_string", "string", ["ABCDEFGHIJKLMNOPQRSTUVHWXYZ"]],
    ["p021", "toggle_string", "string", ["ABCDEFGHIJKLMNOPGQRSTUVVHWXYZ"]],
    ["p022", "toggle_string", "string", ["ABCODHIJKLMNOPQRSTUVSTUVHWXYYZ"]],
    ["p023", "toggle_string", "string", ["BuSSABCODHIJKLMNOPQRSTUVHSTUVHWXYYZB"]],
    ["p024", "toggle_string", "string", ["BuSSABCODHIJKDLMNOPQRSTUVHSTUVHWXYYZB"]],
    ["p025", "toggle_string", "string", ["ABCDEFGHIJRABCDEFGHIJKLMNOPQRSTUVSTUVHWYX"]],
    ["p026", "toggle_string", "string", ["ABCDEFGHIJRABCDEFGHIJKLMNOPQRSTUVSTURVHWYX"]]
]);
