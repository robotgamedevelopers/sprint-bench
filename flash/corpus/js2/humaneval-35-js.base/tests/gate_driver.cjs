// canary: sprint-corpus-5fde043c-070d-42a9-92ef-a0aa5db794d8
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
    ["p000", "max_element", "int", [[1n, 2n, 3n]]],
    ["p001", "max_element", "int", [[5n, 3n, -5n, 2n, -3n, 3n, 9n, 0n, 124n, 1n, -10n]]],
    ["p002", "max_element", "int", [[99n]]],
    ["p003", "max_element", "int", [[0n, 1n]]],
    ["p004", "max_element", "int", [[100n]]],
    ["p005", "max_element", "int", [[101n]]],
    ["p006", "max_element", "int", [[1n, 1n, 1n]]],
    ["p007", "max_element", "int", [[0n, 1n, 0n]]],
    ["p008", "max_element", "int", [[0n, 0n, 0n, 0n]]],
    ["p009", "max_element", "int", [[1n, 1n, 1n, 1n]]],
    ["p010", "max_element", "int", [[-2n, -3n, 0n]]],
    ["p011", "max_element", "int", [[2n, 2n, 2n, 2n]]],
    ["p012", "max_element", "int", [[1n, -1000n]]],
    ["p013", "max_element", "int", [[49n, 100n]]],
    ["p014", "max_element", "int", [[100n, 100n]]],
    ["p015", "max_element", "int", [[-1n, -4n, -5n]]],
    ["p016", "max_element", "int", [[2n, 2n, 2n, 2n, 2n]]],
    ["p017", "max_element", "int", [[-1000n]]],
    ["p018", "max_element", "int", [[3n, 2n, 2n, 2n, 5n]]],
    ["p019", "max_element", "int", [[-1001n]]],
    ["p020", "max_element", "int", [[8n, 7n, 6n, 5n, 4n, 3n]]],
    ["p021", "max_element", "int", [[2n, 2n, 2n, 1n, 2n, 2n]]],
    ["p022", "max_element", "int", [[8n, 6n, 6n, 4n, 6n, 3n]]],
    ["p023", "max_element", "int", [[2n, 2n, 2n, 2n, 2n, 2n]]],
    ["p024", "max_element", "int", [[2n, 1n, 3n, 2n, 2n, 2n]]],
    ["p025", "max_element", "int", [[3n, 2n, 2n, 2n, 2n, 2n]]]
]);
