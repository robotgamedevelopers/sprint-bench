// canary: sprint-corpus-ab49520c-a5f0-4242-9df1-354d4fd750a0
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
    ["p000", "check_consecutive", "bool", [[1n, 2n, 3n, 4n, 5n]]],
    ["p001", "check_consecutive", "bool", [[1n, 2n, 3n, 5n, 6n]]],
    ["p002", "check_consecutive", "bool", [[1n, 2n, 1n]]],
    ["p003", "check_consecutive", "bool", [[4n]]],
    ["p004", "check_consecutive", "bool", [[4n, 9n, 5n]]],
    ["p005", "check_consecutive", "bool", [[1n, 4n, 2n]]],
    ["p006", "check_consecutive", "bool", [[1n, 5n, 2n]]],
    ["p007", "check_consecutive", "bool", [[1n, 4n, 5n]]],
    ["p008", "check_consecutive", "bool", [[0n, 4n, 9n]]],
    ["p009", "check_consecutive", "bool", [[4n, 1n, 1n]]],
    ["p010", "check_consecutive", "bool", [[4n, 9n, 5n, 2n]]],
    ["p011", "check_consecutive", "bool", [[4n, 9n, 5n, 3n]]],
    ["p012", "check_consecutive", "bool", [[0n, 9n, 2n, 9n]]],
    ["p013", "check_consecutive", "bool", [[1n, 4n, 5n, 2n]]],
    ["p014", "check_consecutive", "bool", [[0n, 4n, 2n, 9n]]],
    ["p015", "check_consecutive", "bool", [[4n, 9n, 1n, 5n]]],
    ["p016", "check_consecutive", "bool", [[1n, 4n, 9n, 2n]]],
    ["p017", "check_consecutive", "bool", [[4n, 1n, 9n, 5n]]],
    ["p018", "check_consecutive", "bool", [[5n, 1n, 5n, 2n]]],
    ["p019", "check_consecutive", "bool", [[5n, 1n, 9n, 2n]]],
    ["p020", "check_consecutive", "bool", [[4n, 5n, 1n, 1n]]],
    ["p021", "check_consecutive", "bool", [[4n, 1n, 9n, 10n]]],
    ["p022", "check_consecutive", "bool", [[4n, 1n, 9n, 5n, 2n]]],
    ["p023", "check_consecutive", "bool", [[4n, 4n, 9n, 5n, 2n]]],
    ["p024", "check_consecutive", "bool", [[5n, 1n, 9n, 5n, 2n]]],
    ["p025", "check_consecutive", "bool", [[5n, 1n, 9n, 1n, 2n]]],
    ["p026", "check_consecutive", "bool", [[4n, 1n, 5n, 2n, 9n]]]
]);
