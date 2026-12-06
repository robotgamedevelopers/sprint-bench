// canary: sprint-corpus-c6de6deb-c7e2-4047-90bd-161ce918e5ba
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
    ["p000", "prod_signs", ["optional", "int"], [[1n, 2n, 2n, -4n]]],
    ["p001", "prod_signs", ["optional", "int"], [[0n, 1n]]],
    ["p002", "prod_signs", ["optional", "int"], [[1n, 1n, 1n, 2n, 3n, -1n, 1n]]],
    ["p003", "prod_signs", ["optional", "int"], [[]]],
    ["p004", "prod_signs", ["optional", "int"], [[2n, 4n, 1n, 2n, -1n, -1n, 9n]]],
    ["p005", "prod_signs", ["optional", "int"], [[-1n, 1n, -1n, 1n]]],
    ["p006", "prod_signs", ["optional", "int"], [[-1n, 1n, 1n, 1n]]],
    ["p007", "prod_signs", ["optional", "int"], [[-1n, 1n, 1n, 0n]]],
    ["p008", "prod_signs", ["optional", "int"], [[1n]]],
    ["p009", "prod_signs", ["optional", "int"], [[0n]]],
    ["p010", "prod_signs", ["optional", "int"], [[7n]]],
    ["p011", "prod_signs", ["optional", "int"], [[0n, 0n]]],
    ["p012", "prod_signs", ["optional", "int"], [[-1n]]],
    ["p013", "prod_signs", ["optional", "int"], [[0n, 1n, 0n]]],
    ["p014", "prod_signs", ["optional", "int"], [[1n, 1n, 0n]]],
    ["p015", "prod_signs", ["optional", "int"], [[0n, 1n, 1n]]],
    ["p016", "prod_signs", ["optional", "int"], [[-3n, 1n]]],
    ["p017", "prod_signs", ["optional", "int"], [[0n, 0n, 0n]]],
    ["p018", "prod_signs", ["optional", "int"], [[-1n, 0n, 1n]]],
    ["p019", "prod_signs", ["optional", "int"], [[2n, 2n, 6n]]],
    ["p020", "prod_signs", ["optional", "int"], [[0n, 0n, 0n, 0n]]],
    ["p021", "prod_signs", ["optional", "int"], [[1n, 1n, 1n, 0n]]],
    ["p022", "prod_signs", ["optional", "int"], [[0n, 1n, 4n, 0n]]],
    ["p023", "prod_signs", ["optional", "int"], [[0n, 1n, 1n, 1n]]],
    ["p024", "prod_signs", ["optional", "int"], [[2n, 5n, 10n]]],
    ["p025", "prod_signs", ["optional", "int"], [[-1n, 0n, 1n, 2n]]],
    ["p026", "prod_signs", ["optional", "int"], [[5n, -3n, 0n, 4n]]],
    ["p027", "prod_signs", ["optional", "int"], [[-3n, 5n, -7n]]],
    ["p028", "prod_signs", ["optional", "int"], [[0n, 0n, 0n, -1n]]],
    ["p029", "prod_signs", ["optional", "int"], [[4n, -7n, -7n]]],
    ["p030", "prod_signs", ["optional", "int"], [[0n, 0n, 13n, 0n]]],
    ["p031", "prod_signs", ["optional", "int"], [[1n, -4n, -5n]]]
]);
