// canary: sprint-corpus-f7cefa15-e4a3-4cce-963a-6ce581840fa8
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
    ["p000", "split_arr", ["list", "int"], [[12n, 10n, 5n, 6n, 52n, 36n], 2n]],
    ["p001", "split_arr", ["list", "int"], [[1n, 2n, 3n, 4n], 1n]],
    ["p002", "split_arr", ["list", "int"], [[0n, 1n, 2n, 3n, 4n, 5n, 6n, 7n], 3n]],
    ["p003", "split_arr", ["list", "int"], [[], 0n]],
    ["p004", "split_arr", ["list", "int"], [[1n, 2n, 3n, 1n, 2n, 3n], 3n]],
    ["p005", "split_arr", ["list", "int"], [[1n, 2n, 3n, 1n, 2n, 8n], 3n]],
    ["p006", "split_arr", ["list", "int"], [[1n, 2n, 3n, 1n, 2n, 3n], 4n]],
    ["p007", "split_arr", ["list", "int"], [[1n, 2n, 3n, 1n, 2n, 3n], 5n]],
    ["p008", "split_arr", ["list", "int"], [[7n, 1n, 2n, 3n, 1n, 2n, 3n], 3n]],
    ["p009", "split_arr", ["list", "int"], [[1n, 2n, 4n, 3n, 1n, 2n, 3n], 4n]],
    ["p010", "split_arr", ["list", "int"], [[7n, 1n, 2n, 3n, 1n, 2n, 3n], 6n]],
    ["p011", "split_arr", ["list", "int"], [[7n, 1n, 2n, 3n, 1n, 2n, 3n, 3n], 1n]],
    ["p012", "split_arr", ["list", "int"], [[4n, 6n, 10n, 8n, 6n, 4n, 2n, 8n], 4n]],
    ["p013", "split_arr", ["list", "int"], [[6n, 8n, 0n, 8n, 8n, 4n, 2n, 0n, 2n], 0n]],
    ["p014", "split_arr", ["list", "int"], [[0n, 0n, 75n, 4n, 5n, 3n, 58n, 8n], 0n]],
    ["p015", "split_arr", ["list", "int"], [[4n, 6n, 8n, 0n, 8n, 6n, 4n, 2n, 0n], 3n]],
    ["p016", "split_arr", ["list", "int"], [[6n, 8n, 0n, 8n, 6n, 8n, 4n, 2n, 0n], 3n]],
    ["p017", "split_arr", ["list", "int"], [[2n, 4n, 6n, 8n, 10n, 8n, 6n, 4n, 2n], 7n]],
    ["p018", "split_arr", ["list", "int"], [[4n, 6n, 8n, 10n, 8n, 6n, 4n, 2n, 8n], 7n]],
    ["p019", "split_arr", ["list", "int"], [[4n, 6n, 8n, 10n, 8n, 6n, 4n, 2n, 8n], 4n]],
    ["p020", "split_arr", ["list", "int"], [[2n, 4n, 6n, 8n, 10n, 8n, 6n, 4n, 2n], 4n]],
    ["p021", "split_arr", ["list", "int"], [[4n, 6n, 8n, 10n, 8n, 6n, 4n, 2n, 8n], 8n]],
    ["p022", "split_arr", ["list", "int"], [[2n, 8n, 6n, 8n, 10n, 8n, 6n, 4n, 2n], 7n]],
    ["p023", "split_arr", ["list", "int"], [[7n, 1n, 2n, 3n, 1n, 2n, 3n, 10n, 3n], 1n]],
    ["p024", "split_arr", ["list", "int"], [[7n, 1n, 2n, 3n, 1n, 2n, 3n, 10n, 3n], 0n]],
    ["p025", "split_arr", ["list", "int"], [[2n, 8n, 6n, 8n, 10n, 6n, 4n, 2n, 6n], 8n]],
    ["p026", "split_arr", ["list", "int"], [[2n, 4n, 6n, 8n, 0n, 8n, 6n, 4n, 2n, 0n], 3n]]
]);
