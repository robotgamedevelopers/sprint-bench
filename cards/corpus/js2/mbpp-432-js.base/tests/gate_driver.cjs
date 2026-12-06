// canary: sprint-corpus-d1f65654-8361-4af1-9cac-45f8cffdb2da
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
    ["p000", "median_trapezium", "float", [15n, 25n, 35n]],
    ["p001", "median_trapezium", "float", [10n, 20n, 30n]],
    ["p002", "median_trapezium", "float", [6n, 9n, 4n]],
    ["p003", "median_trapezium", "float", [0n, 0n, 0n]],
    ["p004", "median_trapezium", "float", [-88n, 0n, 0n]],
    ["p005", "median_trapezium", "float", [-88n, 0n, -88n]],
    ["p006", "median_trapezium", "float", [1n, 0n, 1000000n]],
    ["p007", "median_trapezium", "float", [0n, 999999n, 1000000n]],
    ["p008", "median_trapezium", "float", [0n, 1000000n, 999998n]],
    ["p009", "median_trapezium", "float", [1000001n, 0n, 1000000n]],
    ["p010", "median_trapezium", "float", [1000000n, 0n, 1000000n]],
    ["p011", "median_trapezium", "float", [1000001n, 1000000n, 0n]],
    ["p012", "median_trapezium", "float", [0n, 10000001n, 1000000n]],
    ["p013", "median_trapezium", "float", [-88n, 999999n, 10000001n]],
    ["p014", "median_trapezium", "float", [10000000n, 1000001n, 1n]],
    ["p015", "median_trapezium", "float", [-88n, 1000000n, 1000000n]],
    ["p016", "median_trapezium", "float", [0n, 10000002n, 10000002n]],
    ["p017", "median_trapezium", "float", [9999999n, 10000001n, 0n]],
    ["p018", "median_trapezium", "float", [0n, 10000001n, 10000001n]],
    ["p019", "median_trapezium", "float", [999997n, 999998n, 999997n]],
    ["p020", "median_trapezium", "float", [1000001n, 999997n, 999998n]],
    ["p021", "median_trapezium", "float", [-88n, 10000000n, 1000000n]],
    ["p022", "median_trapezium", "float", [999999n, 1000000n, 1000000n]],
    ["p023", "median_trapezium", "float", [1000000n, 999999n, 1000000n]],
    ["p024", "median_trapezium", "float", [999997n, 1000001n, 1000001n]],
    ["p025", "median_trapezium", "float", [999997n, 999998n, 10000000n]],
    ["p026", "median_trapezium", "float", [999999n, 1000000n, 10000001n]]
]);
