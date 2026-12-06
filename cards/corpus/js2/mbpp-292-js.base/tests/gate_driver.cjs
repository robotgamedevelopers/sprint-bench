// canary: sprint-corpus-8be556c4-f807-4c78-972d-de50cb2636b6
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
    ["p000", "find", "int", [10n, 3n]],
    ["p001", "find", "int", [4n, 2n]],
    ["p002", "find", "int", [20n, 5n]],
    ["p003", "find", "int", [0n, 5n]],
    ["p004", "find", "int", [0n, 1n]],
    ["p005", "find", "int", [1n, 1n]],
    ["p006", "find", "int", [0n, 2n]],
    ["p007", "find", "int", [5n, 1n]],
    ["p008", "find", "int", [6n, 1n]],
    ["p009", "find", "int", [2n, 1n]],
    ["p010", "find", "int", [5n, 5n]],
    ["p011", "find", "int", [2n, 2n]],
    ["p012", "find", "int", [6n, 6n]],
    ["p013", "find", "int", [2n, 5n]],
    ["p014", "find", "int", [1n, 6n]],
    ["p015", "find", "int", [2n, 4n]],
    ["p016", "find", "int", [6n, 5n]],
    ["p017", "find", "int", [6n, 2n]],
    ["p018", "find", "int", [7n, 7n]],
    ["p019", "find", "int", [5n, 6n]],
    ["p020", "find", "int", [7n, 4n]],
    ["p021", "find", "int", [1n, 2n]],
    ["p022", "find", "int", [1n, 7n]],
    ["p023", "find", "int", [0n, 4n]],
    ["p024", "find", "int", [7n, 6n]],
    ["p025", "find", "int", [3n, 3n]],
    ["p026", "find", "int", [7n, 5n]]
]);
