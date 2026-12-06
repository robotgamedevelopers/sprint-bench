// canary: sprint-corpus-0cba3cad-9896-4ff1-9bb5-469dd3bd2b40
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
    ["p000", "find_max", "string", [["name", "of", "string"]]],
    ["p001", "find_max", "string", [["name", "enam", "game"]]],
    ["p002", "find_max", "string", [["aaaaaaa", "bb", "cc"]]],
    ["p003", "find_max", "string", [["abc", "cba"]]],
    ["p004", "find_max", "string", [["play", "this", "game", "of", "footbott"]]],
    ["p005", "find_max", "string", [["we", "are", "gonna", "rock"]]],
    ["p006", "find_max", "string", [["we", "are", "a", "mad", "nation"]]],
    ["p007", "find_max", "string", [["this", "is", "a", "prrk"]]],
    ["p008", "find_max", "string", [["b"]]],
    ["p009", "find_max", "string", [["play", "play", "play"]]],
    ["p010", "find_max", "string", [[""]]],
    ["p011", "find_max", "string", [["f"]]],
    ["p012", "find_max", "string", [["q"]]],
    ["p013", "find_max", "string", [["c"]]],
    ["p014", "find_max", "string", [["c", ""]]],
    ["p015", "find_max", "string", [["llo"]]],
    ["p016", "find_max", "string", [["cat"]]],
    ["p017", "find_max", "string", [["cba"]]],
    ["p018", "find_max", "string", [["kiw"]]],
    ["p019", "find_max", "string", [["q", "q"]]],
    ["p020", "find_max", "string", [["ff", ""]]],
    ["p021", "find_max", "string", [["f", "ff"]]],
    ["p022", "find_max", "string", [["defg"]]],
    ["p023", "find_max", "string", [["hello"]]],
    ["p024", "find_max", "string", [["o", "xyx"]]],
    ["p025", "find_max", "string", [["a", "b", "c"]]],
    ["p026", "find_max", "string", [["f", "ff", ""]]],
    ["p027", "find_max", "string", [["cc", "c", ""]]],
    ["p028", "find_max", "string", [["ff", "", ""]]],
    ["p029", "find_max", "string", [["qr", "pqr"]]],
    ["p030", "find_max", "string", [["xyz", "pqr"]]],
    ["p031", "find_max", "string", [["xyx", "wyx"]]],
    ["p032", "find_max", "string", [["cat", "act"]]],
    ["p033", "find_max", "string", [["tac", "act"]]]
]);
