// canary: sprint-corpus-821110dc-dd80-480c-9078-4d0aa9c5b83d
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
    ["p000", "cummulative_sum", "int", [[[1n, 3n], [5n, 6n, 7n], [2n, 6n]]]],
    ["p001", "cummulative_sum", "int", [[[2n, 4n], [6n, 7n, 8n], [3n, 7n]]]],
    ["p002", "cummulative_sum", "int", [[[3n, 5n], [7n, 8n, 9n], [4n, 8n]]]],
    ["p003", "cummulative_sum", "int", [[]]],
    ["p004", "cummulative_sum", "int", [[[10n, -5n]]]],
    ["p005", "cummulative_sum", "int", [[[1n, 2n, 3n]]]],
    ["p006", "cummulative_sum", "int", [[[180n, -2n]]]],
    ["p007", "cummulative_sum", "int", [[[180n, 7n, -2n]]]],
    ["p008", "cummulative_sum", "int", [[[3n, 5n, -2n, -4n, 6n]]]],
    ["p009", "cummulative_sum", "int", [[[10n, -5n], [7n, -2n]]]],
    ["p010", "cummulative_sum", "int", [[[3n, 5n, -2n, -4n, 6n, -4n]]]],
    ["p011", "cummulative_sum", "int", [[[10n, -4n], [7n, -2n, 7n]]]],
    ["p012", "cummulative_sum", "int", [[[7n, 9n, 9n], [1n, 2n, 3n, 1n]]]],
    ["p013", "cummulative_sum", "int", [[[4n, 5n, 6n], [7n, 8n, 9n, 9n]]]],
    ["p014", "cummulative_sum", "int", [[[180n, -2n], [180n, -2n]]]],
    ["p015", "cummulative_sum", "int", [[[0n, 0n, 0n, 0n], [0n, 0n, 0n, 0n, 0n]]]],
    ["p016", "cummulative_sum", "int", [[[7n, 9n, 9n, 9n, 9n], [7n, 8n, 9n, 9n]]]],
    ["p017", "cummulative_sum", "int", [[[10n, -5n], [7n, -2n], [7n, -2n]]]],
    ["p018", "cummulative_sum", "int", [[[10n, -4n], [10n], [7n, -2n, 7n]]]],
    ["p019", "cummulative_sum", "int", [[[1n, 2n, 3n, 4n, 5n, 6n, 7n, 8n, 9n, 10n]]]],
    ["p020", "cummulative_sum", "int", [[[3n, 5n, -2n, -4n, 6n], [-1n, 2n, -3n]]]],
    ["p021", "cummulative_sum", "int", [[[1n, 2n, 3n, 3n, 5n, 6n, 7n, 8n, 9n, 10n]]]],
    ["p022", "cummulative_sum", "int", [[[10n, -5n], [-3n, -8n, 2n], [7n, -2n]]]],
    ["p023", "cummulative_sum", "int", [[[1n, 2n, 3n], [4n, 5n, 6n], [7n, 8n, 9n]]]],
    ["p024", "cummulative_sum", "int", [[[-1n, 7n, 8n, -2n], [-1n, 7n, 8n, -2n]]]],
    ["p025", "cummulative_sum", "int", [[[10n, -5n], [7n, 140n], [10n, -5n]]]],
    ["p026", "cummulative_sum", "int", [[[10n, -4n], [], [7n, -2n, 7n], [10n]]]]
]);
