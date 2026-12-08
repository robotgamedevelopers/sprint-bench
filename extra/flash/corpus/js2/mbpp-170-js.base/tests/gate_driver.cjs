// canary: sprint-corpus-1c046061-57b1-4896-9def-06c552592c0b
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
    ["p000", "sum_range_list", "int", [[2n, 1n, 5n, 6n, 8n, 3n, 4n, 9n, 10n, 11n, 8n, 12n], 8n, 10n]],
    ["p001", "sum_range_list", "int", [[2n, 1n, 5n, 6n, 8n, 3n, 4n, 9n, 10n, 11n, 8n, 12n], 5n, 7n]],
    ["p002", "sum_range_list", "int", [[2n, 1n, 5n, 6n, 8n, 3n, 4n, 9n, 10n, 11n, 8n, 12n], 7n, 10n]],
    ["p003", "sum_range_list", "int", [[0n, 1n, 2n, 3n, 5n, 8n, 13n, 21n, 34n], 3n, 1n]],
    ["p004", "sum_range_list", "int", [[-8n, -1n, 4n, 6n, 9n, 12n, 15n, 18n], 2n, 2n]],
    ["p005", "sum_range_list", "int", [[0n, 1n, 2n, 3n, 5n, 8n, 13n, 21n, 34n], 3n, 0n]],
    ["p006", "sum_range_list", "int", [[-3n, -8n, 5n, 6n, 12n, 15n, 18n, 9n], 2n, 7n]],
    ["p007", "sum_range_list", "int", [[0n, -6n, 2n, 3n, 5n, 8n, 13n, 21n, 34n], 3n, 1n]],
    ["p008", "sum_range_list", "int", [[-3n, -1n, 4n, 6n, 9n, 12n, 15n, 18n], 2n, 5n]],
    ["p009", "sum_range_list", "int", [[0n, 1n, 1n, 2n, 3n, 5n, 8n, 13n, 21n, 34n], 3n, 1n]],
    ["p010", "sum_range_list", "int", [[-8n, -1n, 4n, 6n, 12n, 15n, 19n, 12n], 2n, 6n]],
    ["p011", "sum_range_list", "int", [[-2n, -1n, 0n, 1n, 2n, 3n, 5n, 6n, 7n, 8n], 3n, 7n]],
    ["p012", "sum_range_list", "int", [[-3n, -8n, -1n, 6n, 9n, 12n, 15n, 18n], 7n, 7n]],
    ["p013", "sum_range_list", "int", [[1n, 3n, 5n, 7n, 13n, 15n, 17n, -5n, 19n], 4n, 3n]],
    ["p014", "sum_range_list", "int", [[-2n, -1n, 0n, 1n, 2n, 3n, 5n, 6n, 7n, 8n], 2n, 7n]],
    ["p015", "sum_range_list", "int", [[0n, 1n, 1n, 2n, 3n, 5n, 8n, 13n, 21n, 34n], 1n, 9n]],
    ["p016", "sum_range_list", "int", [[-3n, -8n, -1n, 4n, 6n, 9n, 12n, 15n, 18n], 2n, 3n]],
    ["p017", "sum_range_list", "int", [[-8n, -1n, 4n, 6n, 9n, -2n, 12n, 15n, 18n], 2n, 2n]],
    ["p018", "sum_range_list", "int", [[-8n, -1n, 4n, 6n, 30n, 9n, 12n, 15n, 18n], 2n, 2n]],
    ["p019", "sum_range_list", "int", [[-3n, -8n, -1n, 4n, 6n, 9n, 12n, 15n, 18n], 6n, 2n]],
    ["p020", "sum_range_list", "int", [[-3n, -8n, 5n, 6n, 6n, 12n, 15n, 18n, 9n], 2n, 7n]],
    ["p021", "sum_range_list", "int", [[-3n, 20n, -1n, 4n, 6n, 9n, 12n, 15n, 18n], 6n, 2n]],
    ["p022", "sum_range_list", "int", [[-2n, -1n, 0n, 1n, 2n, 3n, 4n, 5n, 6n, 7n, 8n], 3n, 7n]],
    ["p023", "sum_range_list", "int", [[-3n, -8n, -1n, 4n, 6n, 9n, 12n, 15n, 18n], 2n, 6n]],
    ["p024", "sum_range_list", "int", [[-3n, -8n, -1n, 4n, 6n, 9n, 12n, 15n, 18n], 2n, 7n]],
    ["p025", "sum_range_list", "int", [[-3n, -8n, -1n, 4n, 6n, 9n, 12n, 15n, 18n], 2n, 5n]],
    ["p026", "sum_range_list", "int", [[-3n, -8n, -1n, 4n, 6n, 9n, 12n, 15n, 18n], 2n, 2n]]
]);
