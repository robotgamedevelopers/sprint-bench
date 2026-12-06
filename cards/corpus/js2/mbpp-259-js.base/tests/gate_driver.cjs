// canary: sprint-corpus-d1a242f0-00c0-4faf-9494-55ebdff8ee58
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
    ["p000", "maximize_elements", ["list", ["tuple", "int", "int"]], [[[1n, 3n], [4n, 5n], [2n, 9n], [1n, 10n]], [[6n, 7n], [3n, 9n], [1n, 1n], [7n, 3n]]]],
    ["p001", "maximize_elements", ["list", ["tuple", "int", "int"]], [[[2n, 4n], [5n, 6n], [3n, 10n], [2n, 11n]], [[7n, 8n], [4n, 10n], [2n, 2n], [8n, 4n]]]],
    ["p002", "maximize_elements", ["list", ["tuple", "int", "int"]], [[[3n, 5n], [6n, 7n], [4n, 11n], [3n, 12n]], [[8n, 9n], [5n, 11n], [3n, 3n], [9n, 5n]]]],
    ["p003", "maximize_elements", ["list", ["tuple", "int", "int"]], [[[5n, 6n], [5n, 6n]], [[5n, 6n], [5n, 6n]]]],
    ["p004", "maximize_elements", ["list", ["tuple", "int", "int"]], [[[1n, 2n], [7n, 8n]], [[1n, 2n], [7n, 8n]]]],
    ["p005", "maximize_elements", ["list", ["tuple", "int", "int"]], [[[5n, 6n], [7n, 8n]], [[5n, 6n], [7n, 8n]]]],
    ["p006", "maximize_elements", ["list", ["tuple", "int", "int"]], [[[5n, 6n], [7n, 5n]], [[5n, 6n], [7n, 5n]]]],
    ["p007", "maximize_elements", ["list", ["tuple", "int", "int"]], [[[5n, 3n], [7n, 8n]], [[5n, 3n], [7n, 8n]]]],
    ["p008", "maximize_elements", ["list", ["tuple", "int", "int"]], [[[1n, 2n], [1n, 2n]], [[1n, 2n], [1n, 2n]]]],
    ["p009", "maximize_elements", ["list", ["tuple", "int", "int"]], [[[4n, 6n], [4n, 6n]], [[1n, 2n], [4n, 6n]]]],
    ["p010", "maximize_elements", ["list", ["tuple", "int", "int"]], [[[1n, 2n], [5n, 6n], [7n, 8n]], [[1n, 2n], [5n, 6n], [7n, 8n]]]],
    ["p011", "maximize_elements", ["list", ["tuple", "int", "int"]], [[[5n, 6n], [7n, 8n], [7n, 8n]], [[5n, 6n], [7n, 8n], [5n, 6n]]]],
    ["p012", "maximize_elements", ["list", ["tuple", "int", "int"]], [[[5n, 6n], [7n, 8n], [5n, 6n]], [[5n, 6n], [7n, 8n], [5n, 6n]]]],
    ["p013", "maximize_elements", ["list", ["tuple", "int", "int"]], [[[5n, 6n], [7n, 8n], [7n, 8n]], [[5n, 3n], [7n, 8n], [5n, 6n]]]],
    ["p014", "maximize_elements", ["list", ["tuple", "int", "int"]], [[[7n, 8n], [5n, 6n], [7n, 8n]], [[7n, 8n], [5n, 6n], [7n, 8n]]]],
    ["p015", "maximize_elements", ["list", ["tuple", "int", "int"]], [[[5n, 6n], [7n, 8n], [5n, 6n]], [[5n, 6n], [7n, 5n], [5n, 6n]]]],
    ["p016", "maximize_elements", ["list", ["tuple", "int", "int"]], [[[1n, 2n], [4n, 6n], [7n, 8n]], [[1n, 2n], [4n, 6n], [7n, 8n]]]],
    ["p017", "maximize_elements", ["list", ["tuple", "int", "int"]], [[[5n, 6n], [7n, 8n], [5n, 6n]], [[3n, 6n], [7n, 8n], [5n, 6n]]]],
    ["p018", "maximize_elements", ["list", ["tuple", "int", "int"]], [[[1n, 2n], [4n, 6n], [7n, 8n]], [[1n, 2n], [4n, 6n], [4n, 6n]]]],
    ["p019", "maximize_elements", ["list", ["tuple", "int", "int"]], [[[5n, 6n], [7n, 5n], [5n, 6n]], [[5n, 6n], [7n, 5n], [5n, 6n]]]],
    ["p020", "maximize_elements", ["list", ["tuple", "int", "int"]], [[[3n, 5n], [3n, 4n], [5n, 6n]], [[3n, 5n], [3n, 4n], [5n, 6n]]]],
    ["p021", "maximize_elements", ["list", ["tuple", "int", "int"]], [[[5n, 3n], [7n, 8n], [5n, 6n]], [[5n, 3n], [7n, 8n], [5n, 6n]]]],
    ["p022", "maximize_elements", ["list", ["tuple", "int", "int"]], [[[1n, 2n], [4n, 6n], [4n, 6n]], [[1n, 2n], [4n, 6n], [4n, 6n]]]],
    ["p023", "maximize_elements", ["list", ["tuple", "int", "int"]], [[[5n, 6n], [7n, 8n], [7n, 8n]], [[5n, 6n], [7n, 8n], [7n, 8n]]]],
    ["p024", "maximize_elements", ["list", ["tuple", "int", "int"]], [[[6n, 5n], [2n, 1n], [2n, 1n]], [[6n, 5n], [2n, 1n], [2n, 1n]]]],
    ["p025", "maximize_elements", ["list", ["tuple", "int", "int"]], [[[6n, 3n], [7n, 8n], [5n, 6n]], [[5n, 3n], [7n, 8n], [5n, 6n]]]],
    ["p026", "maximize_elements", ["list", ["tuple", "int", "int"]], [[[1n, 6n], [7n, 8n], [5n, 6n]], [[3n, 6n], [7n, 8n], [5n, 6n]]]]
]);
