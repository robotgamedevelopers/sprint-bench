// canary: sprint-corpus-555cc92f-c9e3-4c56-9919-42e693b8dc24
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
    ["p000", "tuple_modulo", ["list", "int"], [[10n, 4n, 5n, 6n], [5n, 6n, 7n, 5n]]],
    ["p001", "tuple_modulo", ["list", "int"], [[11n, 5n, 6n, 7n], [6n, 7n, 8n, 6n]]],
    ["p002", "tuple_modulo", ["list", "int"], [[12n, 6n, 7n, 8n], [7n, 8n, 9n, 7n]]],
    ["p003", "tuple_modulo", ["list", "int"], [[], []]],
    ["p004", "tuple_modulo", ["list", "int"], [[11n], [10n]]],
    ["p005", "tuple_modulo", ["list", "int"], [[0n, 0n, 0n], [1n, 1n, 1n]]],
    ["p006", "tuple_modulo", ["list", "int"], [[0n, 0n, 0n], [1n, 4n, 1n]]],
    ["p007", "tuple_modulo", ["list", "int"], [[1n, 0n, 1n], [1n, 1n, 1n]]],
    ["p008", "tuple_modulo", ["list", "int"], [[1n, 4n, 1n], [1n, 4n, 1n]]],
    ["p009", "tuple_modulo", ["list", "int"], [[1n, 4n, 1n], [1n, 5n, 30n]]],
    ["p010", "tuple_modulo", ["list", "int"], [[1n, 3n, 1n], [1n, 5n, 30n]]],
    ["p011", "tuple_modulo", ["list", "int"], [[2n, 11n, 5n], [2n, 11n, 5n]]],
    ["p012", "tuple_modulo", ["list", "int"], [[1n, 5n, 30n], [1n, 5n, 30n]]],
    ["p013", "tuple_modulo", ["list", "int"], [[1n, 5n, 30n], [1n, 6n, 30n]]],
    ["p014", "tuple_modulo", ["list", "int"], [[0n, 0n, 0n, 0n], [1n, 4n, 2n, 1n]]],
    ["p015", "tuple_modulo", ["list", "int"], [[2n, 3n, 4n, 5n], [2n, 3n, 4n, 5n]]],
    ["p016", "tuple_modulo", ["list", "int"], [[2n, 5n, 8n, 11n], [2n, 3n, 4n, 5n]]],
    ["p017", "tuple_modulo", ["list", "int"], [[2n, 8n, 11n, 5n], [2n, 3n, 4n, 5n]]],
    ["p018", "tuple_modulo", ["list", "int"], [[0n, 1n, 0n, 0n], [1n, 1n, 20n, 1n]]],
    ["p019", "tuple_modulo", ["list", "int"], [[2n, 3n, 4n, 5n], [2n, 5n, 8n, 11n]]],
    ["p020", "tuple_modulo", ["list", "int"], [[2n, 3n, 4n, 24n], [2n, 3n, 4n, 5n]]],
    ["p021", "tuple_modulo", ["list", "int"], [[10n, 30n, 40n], [10n, 40n, 10n]]],
    ["p022", "tuple_modulo", ["list", "int"], [[2n, 5n, 8n, 11n], [2n, 5n, 8n, 11n]]],
    ["p023", "tuple_modulo", ["list", "int"], [[2n, 5n, 8n, 20n], [2n, 5n, 8n, 11n]]],
    ["p024", "tuple_modulo", ["list", "int"], [[8n, 5n, 8n, 11n], [2n, 5n, 8n, 11n]]],
    ["p025", "tuple_modulo", ["list", "int"], [[9n, 5n, 8n, 11n], [2n, 5n, 8n, 11n]]],
    ["p026", "tuple_modulo", ["list", "int"], [[10n, 40n, 10n], [10n, 30n, 40n]]]
]);
