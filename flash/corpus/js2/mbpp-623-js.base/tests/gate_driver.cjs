// canary: sprint-corpus-bafe97b6-8483-42c5-947d-becfa2d94794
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
    ["p000", "nth_nums", ["list", "int"], [[1n, 2n, 3n, 4n, 5n, 6n, 7n, 8n, 9n, 10n], 2n]],
    ["p001", "nth_nums", ["list", "int"], [[10n, 20n, 30n], 3n]],
    ["p002", "nth_nums", ["list", "int"], [[12n, 15n], 5n]],
    ["p003", "nth_nums", ["list", "int"], [[], 3n]],
    ["p004", "nth_nums", ["list", "int"], [[], 2n]],
    ["p005", "nth_nums", ["list", "int"], [[-50n, 0n, 50n, 100n], 0n]],
    ["p006", "nth_nums", ["list", "int"], [[5n, 0n, 50n, 100n], 1n]],
    ["p007", "nth_nums", ["list", "int"], [[-50n, 0n, 50n, 0n], 1n]],
    ["p008", "nth_nums", ["list", "int"], [[-10n, -5n, 0n, 5n, 10n], 0n]],
    ["p009", "nth_nums", ["list", "int"], [[-10n, 0n, 5n, 9n, 5n], 1n]],
    ["p010", "nth_nums", ["list", "int"], [[-100n, -50n, 0n, 50n, 1n], 0n]],
    ["p011", "nth_nums", ["list", "int"], [[-49n, 0n, 50n, 100n], 1n]],
    ["p012", "nth_nums", ["list", "int"], [[-10n, -5n, 0n, 5n, 10n], 1n]],
    ["p013", "nth_nums", ["list", "int"], [[-100n, -50n, 0n, 50n, 100n], 0n]],
    ["p014", "nth_nums", ["list", "int"], [[-100n, -49n, 0n, 50n, 100n], 0n]],
    ["p015", "nth_nums", ["list", "int"], [[-10n, -5n, 0n, 5n, 10n, 5n], 0n]],
    ["p016", "nth_nums", ["list", "int"], [[5n, 0n, 50n, 99n, 100n], 1n]],
    ["p017", "nth_nums", ["list", "int"], [[-2n, 0n, 2n, -4n, 6n], 4n]],
    ["p018", "nth_nums", ["list", "int"], [[-100n, -50n, 0n, 100n, 100n], 0n]],
    ["p019", "nth_nums", ["list", "int"], [[50n, -100n, -49n, 50n, 100n], 0n]],
    ["p020", "nth_nums", ["list", "int"], [[-10n, -5n, 0n, 5n, 10n], 2n]],
    ["p021", "nth_nums", ["list", "int"], [[-10n, -5n, 0n, 6n, 10n], 2n]],
    ["p022", "nth_nums", ["list", "int"], [[-50n, 0n, 50n, 100n, 0n], 1n]],
    ["p023", "nth_nums", ["list", "int"], [[-100n, -50n, 0n, 50n, 1n, 49n], 0n]],
    ["p024", "nth_nums", ["list", "int"], [[-10n, -5n, 0n, 5n, 10n, 5n], 1n]],
    ["p025", "nth_nums", ["list", "int"], [[-2n, 0n, 2n, -4n, 6n], 5n]],
    ["p026", "nth_nums", ["list", "int"], [[-100n, -50n, 0n, 10n, 50n, 100n], 0n]]
]);
