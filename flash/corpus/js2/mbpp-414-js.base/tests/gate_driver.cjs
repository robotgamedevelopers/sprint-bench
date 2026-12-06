// canary: sprint-corpus-18b388f6-34a3-444a-91b4-0e6b3e3588b3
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
    ["p000", "overlapping", "bool", [[1n, 2n, 3n, 4n, 5n], [6n, 7n, 8n, 9n]]],
    ["p001", "overlapping", "bool", [[1n, 2n, 3n], [4n, 5n, 6n]]],
    ["p002", "overlapping", "bool", [[1n, 4n, 5n], [1n, 4n, 5n]]],
    ["p003", "overlapping", "bool", [[], []]],
    ["p004", "overlapping", "bool", [[1n], [1n]]],
    ["p005", "overlapping", "bool", [[3n], [3n]]],
    ["p006", "overlapping", "bool", [[], [1n, 2n]]],
    ["p007", "overlapping", "bool", [[], [2n, 3n]]],
    ["p008", "overlapping", "bool", [[-93n], []]],
    ["p009", "overlapping", "bool", [[], [2n, 2n]]],
    ["p010", "overlapping", "bool", [[], [3n, 3n]]],
    ["p011", "overlapping", "bool", [[31n], [31n]]],
    ["p012", "overlapping", "bool", [[], [1n, 2n, 3n]]],
    ["p013", "overlapping", "bool", [[1n, 2n, 3n], []]],
    ["p014", "overlapping", "bool", [[2n, 3n], [2n, 3n]]],
    ["p015", "overlapping", "bool", [[], [1n, 2n, 2n]]],
    ["p016", "overlapping", "bool", [[1n, 2n], [1n, 2n]]],
    ["p017", "overlapping", "bool", [[], [2n, 2n, 3n]]],
    ["p018", "overlapping", "bool", [[1n, 1n], [1n, 1n]]],
    ["p019", "overlapping", "bool", [[3n, 4n], [3n, 4n]]],
    ["p020", "overlapping", "bool", [[], [5n, 3n, 3n]]],
    ["p021", "overlapping", "bool", [[3n, 3n], [3n, 3n]]],
    ["p022", "overlapping", "bool", [[3000000n], []]],
    ["p023", "overlapping", "bool", [[2n, 51n], [2n, 51n]]],
    ["p024", "overlapping", "bool", [[1n, 2n, 3n], [-64n]]],
    ["p025", "overlapping", "bool", [[2n, 2n, 3n], [2n, 2n, 3n]]],
    ["p026", "overlapping", "bool", [[2n, 3n, 3n], [2n, 3n, 3n]]]
]);
