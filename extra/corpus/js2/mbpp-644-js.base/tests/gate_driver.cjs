// canary: sprint-corpus-b0ea085d-76ba-493a-9bc6-abccaff1b7c5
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
    ["p000", "reverse_array_upto_k", ["list", "int"], [[1n, 2n, 3n, 4n, 5n, 6n], 4n]],
    ["p001", "reverse_array_upto_k", ["list", "int"], [[4n, 5n, 6n, 7n], 2n]],
    ["p002", "reverse_array_upto_k", ["list", "int"], [[9n, 8n, 7n, 6n, 5n], 3n]],
    ["p003", "reverse_array_upto_k", ["list", "int"], [[6n, 5n, 3n, 2n], 4n]],
    ["p004", "reverse_array_upto_k", ["list", "int"], [[9n, 2n, 5n, 3n], 3n]],
    ["p005", "reverse_array_upto_k", ["list", "int"], [[9n, 2n, 1n, 5n, 3n], 4n]],
    ["p006", "reverse_array_upto_k", ["list", "int"], [[6n, 9n, 2n, 5n, 3n], 5n]],
    ["p007", "reverse_array_upto_k", ["list", "int"], [[9n, 2n, 1n, 5n, 3n], 1n]],
    ["p008", "reverse_array_upto_k", ["list", "int"], [[6n, 2n, 1n, 5n, 3n], 4n]],
    ["p009", "reverse_array_upto_k", ["list", "int"], [[6n, 9n, 2n, 5n, 3n], 2n]],
    ["p010", "reverse_array_upto_k", ["list", "int"], [[5n, 2n, 1n, 5n, 3n], 5n]],
    ["p011", "reverse_array_upto_k", ["list", "int"], [[9n, 2n, 1n, 5n, 3n], 3n]],
    ["p012", "reverse_array_upto_k", ["list", "int"], [[6n, 2n, 5n, 3n, 2n], 4n]],
    ["p013", "reverse_array_upto_k", ["list", "int"], [[6n, 9n, 2n, 5n, 3n], 1n]],
    ["p014", "reverse_array_upto_k", ["list", "int"], [[6n, 1n, 6n, 5n, 3n], 4n]],
    ["p015", "reverse_array_upto_k", ["list", "int"], [[9n, 2n, 1n, 5n, 3n], 2n]],
    ["p016", "reverse_array_upto_k", ["list", "int"], [[6n, 9n, 2n, 1n, 5n, 3n], 4n]],
    ["p017", "reverse_array_upto_k", ["list", "int"], [[6n, 9n, 2n, 1n, 5n, 3n], 5n]],
    ["p018", "reverse_array_upto_k", ["list", "int"], [[9n, 2n, 9n, 1n, 5n, 3n], 4n]],
    ["p019", "reverse_array_upto_k", ["list", "int"], [[9n, 2n, 9n, 1n, 5n, 3n], 1n]],
    ["p020", "reverse_array_upto_k", ["list", "int"], [[6n, 9n, 2n, 1n, 5n, 3n], 3n]],
    ["p021", "reverse_array_upto_k", ["list", "int"], [[6n, 9n, 2n, 1n, 5n, 3n], 2n]],
    ["p022", "reverse_array_upto_k", ["list", "int"], [[6n, 9n, 2n, 1n, 5n, 3n], 1n]],
    ["p023", "reverse_array_upto_k", ["list", "int"], [[9n, 2n, 1n, 5n, 3n, 2n], 1n]],
    ["p024", "reverse_array_upto_k", ["list", "int"], [[6n, 2n, 1n, 6n, 5n, 3n], 4n]],
    ["p025", "reverse_array_upto_k", ["list", "int"], [[5n, 2n, 1n, 6n, 5n, 3n], 5n]],
    ["p026", "reverse_array_upto_k", ["list", "int"], [[9n, 2n, 9n, 1n, 5n, 3n], 3n]]
]);
