// canary: sprint-corpus-b6a15d09-c93c-4c00-90c5-c83eeadd289a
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
    ["p000", "digits", "int", [5n]],
    ["p001", "digits", "int", [54n]],
    ["p002", "digits", "int", [120n]],
    ["p003", "digits", "int", [5014n]],
    ["p004", "digits", "int", [98765n]],
    ["p005", "digits", "int", [5576543n]],
    ["p006", "digits", "int", [2468n]],
    ["p007", "digits", "int", [3n]],
    ["p008", "digits", "int", [2n]],
    ["p009", "digits", "int", [4n]],
    ["p010", "digits", "int", [6n]],
    ["p011", "digits", "int", [7n]],
    ["p012", "digits", "int", [8n]],
    ["p013", "digits", "int", [9n]],
    ["p014", "digits", "int", [1n]],
    ["p015", "digits", "int", [25n]],
    ["p016", "digits", "int", [24n]],
    ["p017", "digits", "int", [23n]],
    ["p018", "digits", "int", [26n]],
    ["p019", "digits", "int", [22n]],
    ["p020", "digits", "int", [47n]],
    ["p021", "digits", "int", [27n]],
    ["p022", "digits", "int", [46n]],
    ["p023", "digits", "int", [45n]],
    ["p024", "digits", "int", [88n]],
    ["p025", "digits", "int", [11n]],
    ["p026", "digits", "int", [43n]],
    ["p027", "digits", "int", [71n]],
    ["p028", "digits", "int", [28n]],
    ["p029", "digits", "int", [10n]],
    ["p030", "digits", "int", [89n]]
]);
