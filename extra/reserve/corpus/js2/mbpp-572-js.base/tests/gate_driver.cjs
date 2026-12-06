// canary: sprint-corpus-3110a92d-b1a1-471f-9a02-efcffe26b206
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
    ["p000", "two_unique_nums", ["list", "int"], [[1n, 2n, 3n, 2n, 3n, 4n, 5n]]],
    ["p001", "two_unique_nums", ["list", "int"], [[1n, 2n, 3n, 2n, 4n, 5n]]],
    ["p002", "two_unique_nums", ["list", "int"], [[1n, 2n, 3n, 4n, 5n]]],
    ["p003", "two_unique_nums", ["list", "int"], [[]]],
    ["p004", "two_unique_nums", ["list", "int"], [[1n]]],
    ["p005", "two_unique_nums", ["list", "int"], [[4n]]],
    ["p006", "two_unique_nums", ["list", "int"], [[0n]]],
    ["p007", "two_unique_nums", ["list", "int"], [[1n, 1n]]],
    ["p008", "two_unique_nums", ["list", "int"], [[1n, 0n]]],
    ["p009", "two_unique_nums", ["list", "int"], [[1n, 8n]]],
    ["p010", "two_unique_nums", ["list", "int"], [[1n, 0n, 0n, 0n]]],
    ["p011", "two_unique_nums", ["list", "int"], [[0n, 1n, 8n, 1n]]],
    ["p012", "two_unique_nums", ["list", "int"], [[1n, 9n, 8n]]],
    ["p013", "two_unique_nums", ["list", "int"], [[0n, 8n, 2n]]],
    ["p014", "two_unique_nums", ["list", "int"], [[0n, 9n, 8n, 2n]]],
    ["p015", "two_unique_nums", ["list", "int"], [[1n, 1n, 2n, 3n, 3n, 4n, 4n, 5n, 5n]]],
    ["p016", "two_unique_nums", ["list", "int"], [[1n, 1n, 2n, 3n, 3n, 4n, 5n, 5n]]],
    ["p017", "two_unique_nums", ["list", "int"], [[1n, 1n, 2n, 2n, 3n, 3n, 4n, 4n, 5n, 5n]]],
    ["p018", "two_unique_nums", ["list", "int"], [[1n, 1n, 2n, 3n, 3n, 4n, 4n, 5n, 5n, 4n]]],
    ["p019", "two_unique_nums", ["list", "int"], [[1n, 1n, 2n, 3n, 3n, 4n, 4n, 5n, 5n, 5n]]],
    ["p020", "two_unique_nums", ["list", "int"], [[1n, 1n, 2n, 2n, 3n, 3n, 4n, 4n, 5n, 5n, 5n]]],
    ["p021", "two_unique_nums", ["list", "int"], [[1n, 1n, 2n, 2n, 3n, 3n, 4n, 4n, 5n, 5n, 3n]]],
    ["p022", "two_unique_nums", ["list", "int"], [[1n, 1n, 2n, 3n, 3n, 4n, 4n, 5n, 4n, 4n]]],
    ["p023", "two_unique_nums", ["list", "int"], [[1n, 7n, 1n, 2n, 3n, 3n, 4n, 4n, 5n, 4n, 4n]]],
    ["p024", "two_unique_nums", ["list", "int"], [[1n, 1n, 2n, 2n, 3n, 3n, 4n, 4n, 5n, 5n, 6n, 6n, 7n, 7n, 8n, 8n]]],
    ["p025", "two_unique_nums", ["list", "int"], [[1n, 1n, 8n, 2n, 2n, 3n, 3n, 4n, 4n, 5n, 5n, 6n, 6n, 7n, 7n, 8n, 8n]]],
    ["p026", "two_unique_nums", ["list", "int"], [[1n, 2n, 3n, 2n, 4n, 5n, 3n, 6n, 4n, 7n, 8n, 9n, 5n, 6n]]]
]);
