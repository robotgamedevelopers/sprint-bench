// canary: sprint-corpus-64613692-3688-4484-97b5-96d94749c6d7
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
    ["p000", "pairs_sum_to_zero", "bool", [[1n, 3n, 5n, 0n]]],
    ["p001", "pairs_sum_to_zero", "bool", [[1n, 3n, -2n, 1n]]],
    ["p002", "pairs_sum_to_zero", "bool", [[1n, 2n, 3n, 7n]]],
    ["p003", "pairs_sum_to_zero", "bool", [[2n, 4n, -5n, 3n, 5n, 7n]]],
    ["p004", "pairs_sum_to_zero", "bool", [[1n]]],
    ["p005", "pairs_sum_to_zero", "bool", [[-3n, 9n, -1n, 3n, 2n, 30n]]],
    ["p006", "pairs_sum_to_zero", "bool", [[-3n, 9n, -1n, 3n, 2n, 31n]]],
    ["p007", "pairs_sum_to_zero", "bool", [[-3n, 9n, -1n, 4n, 2n, 30n]]],
    ["p008", "pairs_sum_to_zero", "bool", [[-3n, 9n, -1n, 4n, 2n, 31n]]],
    ["p009", "pairs_sum_to_zero", "bool", [[]]],
    ["p010", "pairs_sum_to_zero", "bool", [[0n]]],
    ["p011", "pairs_sum_to_zero", "bool", [[5n]]],
    ["p012", "pairs_sum_to_zero", "bool", [[2n]]],
    ["p013", "pairs_sum_to_zero", "bool", [[0n, 0n]]],
    ["p014", "pairs_sum_to_zero", "bool", [[-1n]]],
    ["p015", "pairs_sum_to_zero", "bool", [[-2n]]],
    ["p016", "pairs_sum_to_zero", "bool", [[-4n]]],
    ["p017", "pairs_sum_to_zero", "bool", [[1n, -1n]]],
    ["p018", "pairs_sum_to_zero", "bool", [[0n, 1n]]],
    ["p019", "pairs_sum_to_zero", "bool", [[5n, 5n]]],
    ["p020", "pairs_sum_to_zero", "bool", [[0n, 0n, 0n]]],
    ["p021", "pairs_sum_to_zero", "bool", [[-4n, 5n]]],
    ["p022", "pairs_sum_to_zero", "bool", [[2n, -4n]]],
    ["p023", "pairs_sum_to_zero", "bool", [[-1n, 5n]]],
    ["p024", "pairs_sum_to_zero", "bool", [[0n, 1n, -1n]]],
    ["p025", "pairs_sum_to_zero", "bool", [[1n, -1n, 0n]]],
    ["p026", "pairs_sum_to_zero", "bool", [[2n, -4n, 4n]]],
    ["p027", "pairs_sum_to_zero", "bool", [[-2n, -4n]]],
    ["p028", "pairs_sum_to_zero", "bool", [[2n, 3n, 0n]]],
    ["p029", "pairs_sum_to_zero", "bool", [[0n, 0n, -1n]]],
    ["p030", "pairs_sum_to_zero", "bool", [[-1n, 0n, 1n]]],
    ["p031", "pairs_sum_to_zero", "bool", [[-2n, 2n, -4n]]],
    ["p032", "pairs_sum_to_zero", "bool", [[2n, 3n, 0n, 0n]]]
]);
