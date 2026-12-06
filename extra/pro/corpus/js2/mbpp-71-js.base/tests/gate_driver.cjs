// canary: sprint-corpus-ef6eb0a3-320c-4a0f-98b6-6a5d753303f9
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
    ["p000", "comb_sort", ["list", "int"], [[5n, 15n, 37n, 25n, 79n]]],
    ["p001", "comb_sort", ["list", "int"], [[41n, 32n, 15n, 19n, 22n]]],
    ["p002", "comb_sort", ["list", "int"], [[99n, 15n, 13n, 47n]]],
    ["p003", "comb_sort", ["list", "int"], [[1n, 2n, 2n, 3n, 4n, 7n, 8n, 8n]]],
    ["p004", "comb_sort", ["list", "int"], [[1n, 2n, 3n, 4n, 4n, 7n, 8n, 8n]]],
    ["p005", "comb_sort", ["list", "int"], [[1n, 2n, 3n, 4n, 7n, 8n, 8n, 77n]]],
    ["p006", "comb_sort", ["list", "int"], [[500n, 999n, 1500n, 3000n]]],
    ["p007", "comb_sort", ["list", "int"], [[1n, 2n, 3n, 4n, 4n, 4n, 7n, 7n, 8n]]],
    ["p008", "comb_sort", ["list", "int"], [[1n, 2n, 3n, 4n, 4n, 7n, 7n, 8n, 8n]]],
    ["p009", "comb_sort", ["list", "int"], [[1n, 2n, 3n, 4n, 5n, 6n, 7n, 8n, 9n, 10n]]],
    ["p010", "comb_sort", ["list", "int"], [[1n, 2n, 3n, 4n, 4n, 5n, 7n, 8n, 9n, 10n]]],
    ["p011", "comb_sort", ["list", "int"], [[11n, 11n, 44n, 55n, 66n, 89n, 99n]]],
    ["p012", "comb_sort", ["list", "int"], [[1n, 2n, 3n, 4n, 5n, 6n, 6n, 7n, 9n, 9n, 10n]]],
    ["p013", "comb_sort", ["list", "int"], [[1n, 2n, 3n, 4n, 4n, 5n, 7n, 8n, 9n, 9n, 10n]]],
    ["p014", "comb_sort", ["list", "int"], [[1n, 2n, 3n, 4n, 5n, 6n, 7n, 8n, 9n, 9n, 10n]]],
    ["p015", "comb_sort", ["list", "int"], [[1n, 2n, 3n, 4n, 4n, 5n, 6n, 7n, 8n, 9n, 10n]]],
    ["p016", "comb_sort", ["list", "int"], [[1n, 2n, 3n, 4n, 5n, 6n, 6n, 8n, 9n, 9n, 10n]]],
    ["p017", "comb_sort", ["list", "int"], [[500n, 999n, 1500n, 1500n, 3000n]]],
    ["p018", "comb_sort", ["list", "int"], [[500n, 1000n, 1500n, 2000n, 3000n]]],
    ["p019", "comb_sort", ["list", "int"], [[11n, 11n, 44n, 55n, 66n, 66n, 89n, 99n]]],
    ["p020", "comb_sort", ["list", "int"], [[1n, 2n, 3n, 4n, 4n, 5n, 7n, 8n, 9n, 10n, 100n]]],
    ["p021", "comb_sort", ["list", "int"], [[1n, 2n, 3n, 4n, 4n, 5n, 6n, 7n, 8n, 9n, 9n, 10n]]],
    ["p022", "comb_sort", ["list", "int"], [[1n, 2n, 3n, 4n, 5n, 5n, 6n, 6n, 8n, 9n, 9n, 10n]]],
    ["p023", "comb_sort", ["list", "int"], [[1n, 2n, 3n, 4n, 5n, 6n, 7n, 7n, 8n, 9n, 9n, 10n]]],
    ["p024", "comb_sort", ["list", "int"], [[2n, 3n, 4n, 5n, 6n, 6n, 7n, 9n, 9n, 10n, 6999n]]],
    ["p025", "comb_sort", ["list", "int"], [[8n, 11n, 22n, 33n, 44n, 66n, 77n, 88n, 99n]]],
    ["p026", "comb_sort", ["list", "int"], [[1n, 2n, 3n, 4n, 4n, 5n, 7n, 8n, 9n, 9n, 10n, 99n]]]
]);
