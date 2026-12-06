// canary: sprint-corpus-f569df3b-fbce-414e-9c92-96e8c3c558f3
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
    ["p000", "smallest_change", "int", [[1n, 2n, 3n, 5n, 4n, 7n, 9n, 6n]]],
    ["p001", "smallest_change", "int", [[1n, 2n, 3n, 4n, 3n, 2n, 2n]]],
    ["p002", "smallest_change", "int", [[1n, 4n, 2n]]],
    ["p003", "smallest_change", "int", [[1n, 4n, 4n, 2n]]],
    ["p004", "smallest_change", "int", [[1n, 2n, 3n, 2n, 1n]]],
    ["p005", "smallest_change", "int", [[3n, 1n, 1n, 3n]]],
    ["p006", "smallest_change", "int", [[1n]]],
    ["p007", "smallest_change", "int", [[0n, 1n]]],
    ["p008", "smallest_change", "int", [[]]],
    ["p009", "smallest_change", "int", [[1n, 2n]]],
    ["p010", "smallest_change", "int", [[1n, 2n, 1n]]],
    ["p011", "smallest_change", "int", [[1n, 4n, 1n]]],
    ["p012", "smallest_change", "int", [[1n, 2n, 2n, 1n]]],
    ["p013", "smallest_change", "int", [[1n, 1n, 1n, 1n]]],
    ["p014", "smallest_change", "int", [[1n, 1n, 2n, 1n]]],
    ["p015", "smallest_change", "int", [[1n, 2n, 3n, 4n]]],
    ["p016", "smallest_change", "int", [[1n, 2n, 1n, 1n]]],
    ["p017", "smallest_change", "int", [[1n, 2n, 3n, 4n, 5n]]],
    ["p018", "smallest_change", "int", [[5n, 4n, 3n, 2n, 1n]]],
    ["p019", "smallest_change", "int", [[1n, 2n, 2n, 1n, 2n]]],
    ["p020", "smallest_change", "int", [[1n, 2n, 2n, 2n, 1n]]],
    ["p021", "smallest_change", "int", [[1n, 1n, 3n, 4n, 5n]]],
    ["p022", "smallest_change", "int", [[5n, 4n, 2n, 1n, 1n]]],
    ["p023", "smallest_change", "int", [[5n, 5n, 3n, 2n, 1n]]],
    ["p024", "smallest_change", "int", [[4n, 2n, 1n, 1n, 3n]]],
    ["p025", "smallest_change", "int", [[1n, 2n, 2n, 1n, 1n]]],
    ["p026", "smallest_change", "int", [[1n, 2n, 3n, 4n, 4n]]],
    ["p027", "smallest_change", "int", [[1n, 1n, 2n, 3n, 4n]]],
    ["p028", "smallest_change", "int", [[5n, 5n, 3n, 2n, 0n]]],
    ["p029", "smallest_change", "int", [[2n, 2n, 2n, 2n, 2n]]],
    ["p030", "smallest_change", "int", [[1n, 1n, 2n, 2n, 1n, 1n]]],
    ["p031", "smallest_change", "int", [[1n, 2n, 2n, 2n, 1n, 2n]]]
]);
