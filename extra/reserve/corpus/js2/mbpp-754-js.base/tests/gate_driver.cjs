// canary: sprint-corpus-2da6bee6-f338-440f-9f4e-04f13ebbf530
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
    ["p000", "extract_index_list", ["list", "int"], [[1n, 1n, 3n, 4n, 5n, 6n, 7n], [0n, 1n, 2n, 3n, 4n, 5n, 7n], [0n, 1n, 2n, 3n, 4n, 5n, 7n]]],
    ["p001", "extract_index_list", ["list", "int"], [[1n, 1n, 3n, 4n, 5n, 6n, 7n], [0n, 1n, 2n, 3n, 4n, 6n, 5n], [0n, 1n, 2n, 3n, 4n, 6n, 7n]]],
    ["p002", "extract_index_list", ["list", "int"], [[1n, 1n, 3n, 4n, 6n, 5n, 6n], [0n, 1n, 2n, 3n, 4n, 5n, 7n], [0n, 1n, 2n, 3n, 4n, 5n, 7n]]],
    ["p003", "extract_index_list", ["list", "int"], [[1n, 2n, 3n, 4n, 6n, 6n, 6n], [0n, 1n, 2n, 3n, 4n, 5n, 7n], [0n, 1n, 2n, 3n, 4n, 5n, 7n]]],
    ["p004", "extract_index_list", ["list", "int"], [[], [], []]],
    ["p005", "extract_index_list", ["list", "int"], [[10n, 30n], [0n, 10n], [0n, 10n]]],
    ["p006", "extract_index_list", ["list", "int"], [[1n, 2n, 3n], [3n, 2n, 3n], [3n, 2n, 3n]]],
    ["p007", "extract_index_list", ["list", "int"], [[1n, 2n, 3n], [1n, 3n, 3n], [1n, 2n, 3n]]],
    ["p008", "extract_index_list", ["list", "int"], [[1n, 2n, 3n], [1n, 2n, 3n], [1n, 2n, 3n]]],
    ["p009", "extract_index_list", ["list", "int"], [[10n, 20n, 30n], [0n, 10n], [10n, 15n, 20n]]],
    ["p010", "extract_index_list", ["list", "int"], [[10n, 20n], [10n, 20n], [10n, 20n]]],
    ["p011", "extract_index_list", ["list", "int"], [[2n, 3n, 4n, 5n], [9n, 8n, 7n, 6n, 5n], [6n, 7n, 8n]]],
    ["p012", "extract_index_list", ["list", "int"], [[10n, 20n, 30n], [0n, 5n, 10n], [10n, 15n, 20n]]],
    ["p013", "extract_index_list", ["list", "int"], [[10n, 20n, 30n], [0n, 5n, 10n], [10n, 20n, 30n]]],
    ["p014", "extract_index_list", ["list", "int"], [[1n, 2n, 4n, 5n], [1n, 2n, 4n, 5n], [9n, 8n, 7n, 6n, 5n, 9n]]],
    ["p015", "extract_index_list", ["list", "int"], [[2n, 3n, 4n, 5n], [2n, 3n, 4n, 5n], [9n, 8n, 7n, 6n, 5n, 6n]]],
    ["p016", "extract_index_list", ["list", "int"], [[2n, 3n, 4n, 5n], [9n, 8n, 7n, 6n, 5n, 6n], [2n, 3n, 4n, 5n]]],
    ["p017", "extract_index_list", ["list", "int"], [[-20n, 20n, 30n], [5n, 10n, 10n], [-20n, 20n, 30n]]],
    ["p018", "extract_index_list", ["list", "int"], [[1n, 2n, 3n, 4n, 5n], [8n, 7n, 6n, 5n], [6n, 7n, 8n, 9n, 10n]]],
    ["p019", "extract_index_list", ["list", "int"], [[10n, 20n, 30n], [0n, 5n, 10n, 10n], [0n, 5n, 10n, 10n]]],
    ["p020", "extract_index_list", ["list", "int"], [[1n, 2n, 4n, 5n], [1n, 2n, 4n, 5n], [9n, 8n, 7n, 6n, 5n, 9n, 9n]]],
    ["p021", "extract_index_list", ["list", "int"], [[1n, 2n, 3n, 4n, 5n], [9n, 8n, 7n, 6n, 5n], [6n, 7n, 8n, 9n, 10n]]],
    ["p022", "extract_index_list", ["list", "int"], [[10n, 20n, 31n], [0n, 5n, 10n], [10n, 15n, 15n, 20n, 20n]]],
    ["p023", "extract_index_list", ["list", "int"], [[10n, 20n, 30n], [0n, 5n, 10n, 10n], [10n, 19n, 15n, 20n]]],
    ["p024", "extract_index_list", ["list", "int"], [[1n, 2n, 3n, 4n, 5n], [6n, 7n, 8n, 9n, 10n], [9n, 8n, 7n, 6n, 5n]]],
    ["p025", "extract_index_list", ["list", "int"], [[2n, 3n, 4n, 5n, 3n], [9n, 8n, 7n, 6n, 5n, 6n], [2n, 3n, 4n, 5n, 3n]]],
    ["p026", "extract_index_list", ["list", "int"], [[2n, 6n, 8n, 7n, 8n], [2n, 6n, 8n, 7n, 8n], [9n, 8n, 7n, 6n, -54n]]],
    ["p027", "extract_index_list", ["list", "int"], [[10n, 10n, 20n, 30n], [10n, 15n, 15n], [10n, 15n, 15n]]]
]);
