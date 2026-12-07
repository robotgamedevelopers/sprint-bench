// canary: sprint-corpus-ebcedbe9-8b56-4450-9f35-6842be0b7907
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
    ["p000", "is_sorted", "bool", [[5n]]],
    ["p001", "is_sorted", "bool", [[1n, 2n, 3n, 4n, 5n]]],
    ["p002", "is_sorted", "bool", [[1n, 3n, 2n, 4n, 5n]]],
    ["p003", "is_sorted", "bool", [[1n, 2n, 3n, 4n, 5n, 6n]]],
    ["p004", "is_sorted", "bool", [[1n, 2n, 3n, 4n, 5n, 6n, 7n]]],
    ["p005", "is_sorted", "bool", [[1n, 3n, 2n, 4n, 5n, 6n, 7n]]],
    ["p006", "is_sorted", "bool", [[]]],
    ["p007", "is_sorted", "bool", [[1n]]],
    ["p008", "is_sorted", "bool", [[3n, 2n, 1n]]],
    ["p009", "is_sorted", "bool", [[1n, 2n, 2n, 2n, 3n, 4n]]],
    ["p010", "is_sorted", "bool", [[1n, 2n, 3n, 3n, 3n, 4n]]],
    ["p011", "is_sorted", "bool", [[1n, 2n, 2n, 3n, 3n, 4n]]],
    ["p012", "is_sorted", "bool", [[1n, 2n, 3n, 4n]]],
    ["p013", "is_sorted", "bool", [[2n]]],
    ["p014", "is_sorted", "bool", [[0n, 3n]]],
    ["p015", "is_sorted", "bool", [[1n, 9n]]],
    ["p016", "is_sorted", "bool", [[1n, 8n]]],
    ["p017", "is_sorted", "bool", [[1n, 1n]]],
    ["p018", "is_sorted", "bool", [[1n, 4n, 4n]]],
    ["p019", "is_sorted", "bool", [[1n, 1n, 9n]]],
    ["p020", "is_sorted", "bool", [[0n, 2n, 4n]]],
    ["p021", "is_sorted", "bool", [[1n, 3n, 9n]]],
    ["p022", "is_sorted", "bool", [[0n, 0n, 2n]]],
    ["p023", "is_sorted", "bool", [[4n, 3n, 2n]]],
    ["p024", "is_sorted", "bool", [[5n, 3n, 2n]]],
    ["p025", "is_sorted", "bool", [[0n, 3n, 2n]]],
    ["p026", "is_sorted", "bool", [[1n, 6n, 4n]]],
    ["p027", "is_sorted", "bool", [[1n, 7n, 5n]]],
    ["p028", "is_sorted", "bool", [[0n, 2n, 3n, 4n]]],
    ["p029", "is_sorted", "bool", [[0n, 2n, 4n, 4n]]],
    ["p030", "is_sorted", "bool", [[1n, 1n, 2n, 9n]]],
    ["p031", "is_sorted", "bool", [[0n, 1n, 4n, 4n]]],
    ["p032", "is_sorted", "bool", [[0n, 0n, 2n, 2n]]],
    ["p033", "is_sorted", "bool", [[10n, 8n, 9n]]],
    ["p034", "is_sorted", "bool", [[4n, 3n, 2n, 1n]]],
    ["p035", "is_sorted", "bool", [[4n, 1n, 3n, 2n]]],
    ["p036", "is_sorted", "bool", [[1n, 0n, 2n, 3n]]]
]);
