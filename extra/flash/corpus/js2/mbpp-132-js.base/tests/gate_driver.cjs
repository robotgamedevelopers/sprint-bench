// canary: sprint-corpus-75ca8117-2113-46b0-9ba5-bb7cd5824f45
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
    ["p000", "tup_string", "string", [["e", "x", "e", "r", "c", "i", "s", "e", "s"]]],
    ["p001", "tup_string", "string", [["p", "y", "t", "h", "o", "n"]]],
    ["p002", "tup_string", "string", [["p", "r", "o", "g", "r", "a", "m"]]],
    ["p003", "tup_string", "string", [[]]],
    ["p004", "tup_string", "string", [["a"]]],
    ["p005", "tup_string", "string", [["a", ""]]],
    ["p006", "tup_string", "string", [["", "a"]]],
    ["p007", "tup_string", "string", [["a", "a"]]],
    ["p008", "tup_string", "string", [["a", "", ""]]],
    ["p009", "tup_string", "string", [["aa", "a"]]],
    ["p010", "tup_string", "string", [["a", "aa", "a"]]],
    ["p011", "tup_string", "string", [["ZvCNAMhN"]]],
    ["p012", "tup_string", "string", [["aa", "VekfW", "a"]]],
    ["p013", "tup_string", "string", [["Z", "a", "a", "a", "a"]]],
    ["p014", "tup_string", "string", [["aa", "aFELUEpZ"]]],
    ["p015", "tup_string", "string", [["aa", "VekfW", "aa"]]],
    ["p016", "tup_string", "string", [["aZZ", "aFELUEpZ"]]],
    ["p017", "tup_string", "string", [["", "a", "a", "a", "Z", "a"]]],
    ["p018", "tup_string", "string", [["aa", "ZvCAMhN", "a"]]],
    ["p019", "tup_string", "string", [["a", "PBEOJoMiY", ""]]],
    ["p020", "tup_string", "string", [["Z", "a", "a", "a", "Z", "a"]]],
    ["p021", "tup_string", "string", [["aa", "mKxDJTaa", "a"]]],
    ["p022", "tup_string", "string", [["aa", "ZvCAMhN", "aa"]]],
    ["p023", "tup_string", "string", [["aa", "mKxDJTaa", "aa"]]],
    ["p024", "tup_string", "string", [["ZZ", "aa", "a", "aa", "aa"]]],
    ["p025", "tup_string", "string", [["ZZZ", "a", "aFELUEpa"]]],
    ["p026", "tup_string", "string", [["aa", "ZvCAMhN", "a", "aa"]]]
]);
