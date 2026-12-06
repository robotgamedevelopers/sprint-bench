// canary: sprint-corpus-3f2d6718-3f98-4d4b-9540-c7f199b6f953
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
    ["p000", "eat", ["list", "int"], [5n, 6n, 10n]],
    ["p001", "eat", ["list", "int"], [4n, 8n, 9n]],
    ["p002", "eat", ["list", "int"], [1n, 10n, 10n]],
    ["p003", "eat", ["list", "int"], [2n, 11n, 5n]],
    ["p004", "eat", ["list", "int"], [4n, 5n, 7n]],
    ["p005", "eat", ["list", "int"], [4n, 5n, 1n]],
    ["p006", "eat", ["list", "int"], [0n, 0n, 0n]],
    ["p007", "eat", ["list", "int"], [5n, 0n, 5n]],
    ["p008", "eat", ["list", "int"], [2n, 2n, 2n]],
    ["p009", "eat", ["list", "int"], [0n, 0n, 5n]],
    ["p010", "eat", ["list", "int"], [0n, 0n, 1n]],
    ["p011", "eat", ["list", "int"], [1n, 0n, 1n]],
    ["p012", "eat", ["list", "int"], [6n, 0n, 6n]],
    ["p013", "eat", ["list", "int"], [0n, 4n, 0n]],
    ["p014", "eat", ["list", "int"], [0n, 5n, 1n]],
    ["p015", "eat", ["list", "int"], [3n, 9n, 4n]],
    ["p016", "eat", ["list", "int"], [4n, 5n, 5n]],
    ["p017", "eat", ["list", "int"], [0n, 1n, 1n]],
    ["p018", "eat", ["list", "int"], [9n, 0n, 7n]],
    ["p019", "eat", ["list", "int"], [1n, 9n, 0n]],
    ["p020", "eat", ["list", "int"], [0n, 6n, 7n]],
    ["p021", "eat", ["list", "int"], [0n, 7n, 7n]],
    ["p022", "eat", ["list", "int"], [0n, 5n, 5n]],
    ["p023", "eat", ["list", "int"], [6n, 1n, 7n]],
    ["p024", "eat", ["list", "int"], [2n, 3n, 1n]],
    ["p025", "eat", ["list", "int"], [0n, 10n, 5n]],
    ["p026", "eat", ["list", "int"], [1n, 10n, 5n]],
    ["p027", "eat", ["list", "int"], [5n, 6n, 6n]],
    ["p028", "eat", ["list", "int"], [5n, 5n, 5n]],
    ["p029", "eat", ["list", "int"], [7n, 7n, 6n]]
]);
