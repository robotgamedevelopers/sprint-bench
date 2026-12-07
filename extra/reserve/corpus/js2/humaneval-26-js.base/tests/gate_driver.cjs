// canary: sprint-corpus-b2542513-a536-4840-917e-87c2418e725e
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
    ["p000", "remove_duplicates", ["list", "int"], [[]]],
    ["p001", "remove_duplicates", ["list", "int"], [[1n, 2n, 3n, 4n]]],
    ["p002", "remove_duplicates", ["list", "int"], [[1n, 2n, 3n, 2n, 4n, 3n, 5n]]],
    ["p003", "remove_duplicates", ["list", "int"], [[1n]]],
    ["p004", "remove_duplicates", ["list", "int"], [[1n, 1n]]],
    ["p005", "remove_duplicates", ["list", "int"], [[2n, 2n, 2n]]],
    ["p006", "remove_duplicates", ["list", "int"], [[1n, 1n, 1n]]],
    ["p007", "remove_duplicates", ["list", "int"], [[10n, 10n]]],
    ["p008", "remove_duplicates", ["list", "int"], [[2n, 2n, 4n]]],
    ["p009", "remove_duplicates", ["list", "int"], [[2n, 2n, 2n, 2n]]],
    ["p010", "remove_duplicates", ["list", "int"], [[1n, 1n, 1n, 1n]]],
    ["p011", "remove_duplicates", ["list", "int"], [[1n, 1n, 1n, 1n, 1n]]],
    ["p012", "remove_duplicates", ["list", "int"], [[2n, 2n, 2n, 2n, 2n]]],
    ["p013", "remove_duplicates", ["list", "int"], [[2n, 1n, 2n, 1n, 1n]]],
    ["p014", "remove_duplicates", ["list", "int"], [[2n, 1n, 1n, 1n, 1n]]],
    ["p015", "remove_duplicates", ["list", "int"], [[20n, 10n, 10n]]],
    ["p016", "remove_duplicates", ["list", "int"], [[1n, 1n, 1n, 1n, 1n, 1n]]],
    ["p017", "remove_duplicates", ["list", "int"], [[2n, 1n, 2n, 1n, 1n, 1n]]],
    ["p018", "remove_duplicates", ["list", "int"], [[0n, 0n, 0n, 0n, 0n, 0n]]],
    ["p019", "remove_duplicates", ["list", "int"], [[2n, 1n, 2n, 3n, 1n, 1n]]],
    ["p020", "remove_duplicates", ["list", "int"], [[-1n, 0n, 0n, -1n, 1n]]],
    ["p021", "remove_duplicates", ["list", "int"], [[7n, 10n, 6n]]],
    ["p022", "remove_duplicates", ["list", "int"], [[-1n, 0n, 1n, 0n, -1n, 1n]]],
    ["p023", "remove_duplicates", ["list", "int"], [[2n, 1n, 2n, 2n, 1n, 1n, 1n]]],
    ["p024", "remove_duplicates", ["list", "int"], [[1n, -1n, 0n, 1n, -1n, 0n]]],
    ["p025", "remove_duplicates", ["list", "int"], [[10n, 11n, 10n, 10n]]],
    ["p026", "remove_duplicates", ["list", "int"], [[2n, 2n, 2n, 2n, 2n, 2n, 2n]]]
]);
