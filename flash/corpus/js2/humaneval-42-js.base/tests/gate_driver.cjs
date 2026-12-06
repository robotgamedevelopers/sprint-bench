// canary: sprint-corpus-bbf2c96d-2162-4728-912c-545ec826d355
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
    ["p000", "incr_list", ["list", "int"], [[]]],
    ["p001", "incr_list", ["list", "int"], [[3n, 2n, 1n]]],
    ["p002", "incr_list", ["list", "int"], [[5n, 2n, 5n, 2n, 3n, 3n, 9n, 0n, 123n]]],
    ["p003", "incr_list", ["list", "int"], [[7n]]],
    ["p004", "incr_list", ["list", "int"], [[0n]]],
    ["p005", "incr_list", ["list", "int"], [[-5n]]],
    ["p006", "incr_list", ["list", "int"], [[7n, 7n]]],
    ["p007", "incr_list", ["list", "int"], [[7n, 6n]]],
    ["p008", "incr_list", ["list", "int"], [[8n, 7n]]],
    ["p009", "incr_list", ["list", "int"], [[3n, 7n]]],
    ["p010", "incr_list", ["list", "int"], [[6n, 6n]]],
    ["p011", "incr_list", ["list", "int"], [[0n, 6n]]],
    ["p012", "incr_list", ["list", "int"], [[-2n, -1n]]],
    ["p013", "incr_list", ["list", "int"], [[7n, 6n, 6n]]],
    ["p014", "incr_list", ["list", "int"], [[7n, 8n, 7n]]],
    ["p015", "incr_list", ["list", "int"], [[9999n, 7n]]],
    ["p016", "incr_list", ["list", "int"], [[0n, 0n, 0n, 0n]]],
    ["p017", "incr_list", ["list", "int"], [[2n, 2n, 2n, 2n]]],
    ["p018", "incr_list", ["list", "int"], [[1n, 0n, 0n, 0n]]],
    ["p019", "incr_list", ["list", "int"], [[1n, 1n, 0n, 0n]]],
    ["p020", "incr_list", ["list", "int"], [[7n, 6n, 6n, 7n]]],
    ["p021", "incr_list", ["list", "int"], [[6n, 6n, 7n, 7n]]],
    ["p022", "incr_list", ["list", "int"], [[80000n, 7n]]],
    ["p023", "incr_list", ["list", "int"], [[7n, 7n, 7n, 7n]]],
    ["p024", "incr_list", ["list", "int"], [[-10n, 0n, 10n]]],
    ["p025", "incr_list", ["list", "int"], [[2n, -1n, 500n]]],
    ["p026", "incr_list", ["list", "int"], [[-1n, -5n, -5n]]]
]);
