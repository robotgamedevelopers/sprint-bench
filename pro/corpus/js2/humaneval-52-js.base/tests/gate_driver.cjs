// canary: sprint-corpus-9907dac2-e396-4ced-9462-0e09255aebb1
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
    ["p000", "below_threshold", "bool", [[1n, 2n, 4n, 10n], 100n]],
    ["p001", "below_threshold", "bool", [[1n, 20n, 4n, 10n], 5n]],
    ["p002", "below_threshold", "bool", [[1n, 20n, 4n, 10n], 21n]],
    ["p003", "below_threshold", "bool", [[1n, 20n, 4n, 10n], 22n]],
    ["p004", "below_threshold", "bool", [[1n, 8n, 4n, 10n], 11n]],
    ["p005", "below_threshold", "bool", [[1n, 8n, 4n, 10n], 10n]],
    ["p006", "below_threshold", "bool", [[], 5n]],
    ["p007", "below_threshold", "bool", [[], 0n]],
    ["p008", "below_threshold", "bool", [[], 1n]],
    ["p009", "below_threshold", "bool", [[], -1n]],
    ["p010", "below_threshold", "bool", [[], -2n]],
    ["p011", "below_threshold", "bool", [[4n], 5n]],
    ["p012", "below_threshold", "bool", [[], 999n]],
    ["p013", "below_threshold", "bool", [[5n], 5n]],
    ["p014", "below_threshold", "bool", [[], 1000n]],
    ["p015", "below_threshold", "bool", [[], 1001n]],
    ["p016", "below_threshold", "bool", [[], 2000n]],
    ["p017", "below_threshold", "bool", [[10n], 5n]],
    ["p018", "below_threshold", "bool", [[1n, 3n, 4n], 4n]],
    ["p019", "below_threshold", "bool", [[1n, 5n, 7n], 10n]],
    ["p020", "below_threshold", "bool", [[1n, 3n, 4n], 2n]],
    ["p021", "below_threshold", "bool", [[3n, 5n, 7n], 11n]],
    ["p022", "below_threshold", "bool", [[], 7000000n]],
    ["p023", "below_threshold", "bool", [[5n, 5n, 5n], 5n]],
    ["p024", "below_threshold", "bool", [[0n, 0n, 0n, 0n], 1n]],
    ["p025", "below_threshold", "bool", [[1n, 3n, 7n, 5n], 8n]],
    ["p026", "below_threshold", "bool", [[-2n, -4n], -4n]],
    ["p027", "below_threshold", "bool", [[1n, 3n, 7n, 5n], 9n]],
    ["p028", "below_threshold", "bool", [[-2n, -4n], -5n]],
    ["p029", "below_threshold", "bool", [[-3n, -2n, 4n], 8n]]
]);
