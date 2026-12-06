// canary: sprint-corpus-d0a0d250-3ce6-4aab-97d3-98b10cd3a465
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
    ["p000", "validate", "bool", [1234n]],
    ["p001", "validate", "bool", [51241n]],
    ["p002", "validate", "bool", [321n]],
    ["p003", "validate", "bool", [9n]],
    ["p004", "validate", "bool", [8n]],
    ["p005", "validate", "bool", [7n]],
    ["p006", "validate", "bool", [6n]],
    ["p007", "validate", "bool", [5n]],
    ["p008", "validate", "bool", [4n]],
    ["p009", "validate", "bool", [3n]],
    ["p010", "validate", "bool", [2n]],
    ["p011", "validate", "bool", [1n]],
    ["p012", "validate", "bool", [12n]],
    ["p013", "validate", "bool", [74n]],
    ["p014", "validate", "bool", [0n]],
    ["p015", "validate", "bool", [75n]],
    ["p016", "validate", "bool", [76n]],
    ["p017", "validate", "bool", [77n]],
    ["p018", "validate", "bool", [72n]],
    ["p019", "validate", "bool", [13n]],
    ["p020", "validate", "bool", [73n]],
    ["p021", "validate", "bool", [78n]],
    ["p022", "validate", "bool", [79n]],
    ["p023", "validate", "bool", [71n]],
    ["p024", "validate", "bool", [14n]],
    ["p025", "validate", "bool", [69n]],
    ["p026", "validate", "bool", [29n]]
]);
