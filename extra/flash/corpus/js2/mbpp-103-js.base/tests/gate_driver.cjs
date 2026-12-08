// canary: sprint-corpus-f6273564-e281-4049-93b3-209329f12b7d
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
    ["p000", "eulerian_num", "int", [3n, 1n]],
    ["p001", "eulerian_num", "int", [4n, 1n]],
    ["p002", "eulerian_num", "int", [5n, 3n]],
    ["p003", "eulerian_num", "int", [0n, 0n]],
    ["p004", "eulerian_num", "int", [1n, 1n]],
    ["p005", "eulerian_num", "int", [1n, 2n]],
    ["p006", "eulerian_num", "int", [1n, 0n]],
    ["p007", "eulerian_num", "int", [0n, 2n]],
    ["p008", "eulerian_num", "int", [0n, 1n]],
    ["p009", "eulerian_num", "int", [2n, 1n]],
    ["p010", "eulerian_num", "int", [2n, 0n]],
    ["p011", "eulerian_num", "int", [2n, 2n]],
    ["p012", "eulerian_num", "int", [2n, 3n]],
    ["p013", "eulerian_num", "int", [3n, 2n]],
    ["p014", "eulerian_num", "int", [1n, 3n]],
    ["p015", "eulerian_num", "int", [0n, 3n]],
    ["p016", "eulerian_num", "int", [2n, 4n]],
    ["p017", "eulerian_num", "int", [1n, 4n]],
    ["p018", "eulerian_num", "int", [4n, 4n]],
    ["p019", "eulerian_num", "int", [4n, 0n]],
    ["p020", "eulerian_num", "int", [3n, 0n]],
    ["p021", "eulerian_num", "int", [0n, 4n]],
    ["p022", "eulerian_num", "int", [3n, 4n]],
    ["p023", "eulerian_num", "int", [5n, 4n]],
    ["p024", "eulerian_num", "int", [3n, 3n]],
    ["p025", "eulerian_num", "int", [4n, 5n]],
    ["p026", "eulerian_num", "int", [5n, 0n]]
]);
