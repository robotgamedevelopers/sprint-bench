// canary: sprint-corpus-b2a2fe0f-8ebb-4e8a-96da-fe648161c06d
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
    ["p000", "maximum", ["list", "int"], [[-3n, -4n, 5n], 3n]],
    ["p001", "maximum", ["list", "int"], [[4n, -4n, 4n], 2n]],
    ["p002", "maximum", ["list", "int"], [[-3n, 2n, 1n, 2n, -1n, -2n, 1n], 1n]],
    ["p003", "maximum", ["list", "int"], [[123n, -123n, 20n, 0n, 1n, 2n, -3n], 3n]],
    ["p004", "maximum", ["list", "int"], [[-123n, 20n, 0n, 1n, 2n, -3n], 4n]],
    ["p005", "maximum", ["list", "int"], [[5n, 15n, 0n, 3n, -13n, -8n, 0n], 7n]],
    ["p006", "maximum", ["list", "int"], [[-1n, 0n, 2n, 5n, 3n, -10n], 2n]],
    ["p007", "maximum", ["list", "int"], [[1n, 0n, 5n, -7n], 1n]],
    ["p008", "maximum", ["list", "int"], [[4n, -4n], 2n]],
    ["p009", "maximum", ["list", "int"], [[-10n, 10n], 2n]],
    ["p010", "maximum", ["list", "int"], [[1n, 2n, 3n, -23n, 243n, -400n, 0n], 0n]],
    ["p011", "maximum", ["list", "int"], [[1n], 0n]],
    ["p012", "maximum", ["list", "int"], [[0n], 0n]],
    ["p013", "maximum", ["list", "int"], [[0n], 1n]],
    ["p014", "maximum", ["list", "int"], [[-3n], 0n]],
    ["p015", "maximum", ["list", "int"], [[1n], 1n]],
    ["p016", "maximum", ["list", "int"], [[7n], 1n]],
    ["p017", "maximum", ["list", "int"], [[11n], 0n]],
    ["p018", "maximum", ["list", "int"], [[4n], 1n]],
    ["p019", "maximum", ["list", "int"], [[-1n], 0n]],
    ["p020", "maximum", ["list", "int"], [[1n, 1n], 0n]],
    ["p021", "maximum", ["list", "int"], [[0n, 0n], 0n]],
    ["p022", "maximum", ["list", "int"], [[1n, 4n], 0n]],
    ["p023", "maximum", ["list", "int"], [[9n, 0n], 0n]],
    ["p024", "maximum", ["list", "int"], [[244n], 0n]],
    ["p025", "maximum", ["list", "int"], [[-3n, 1n], 0n]],
    ["p026", "maximum", ["list", "int"], [[1n, 1n], 1n]],
    ["p027", "maximum", ["list", "int"], [[0n, 0n], 1n]],
    ["p028", "maximum", ["list", "int"], [[1n, 4n], 1n]],
    ["p029", "maximum", ["list", "int"], [[11n], 1n]],
    ["p030", "maximum", ["list", "int"], [[-1n, 0n], 0n]],
    ["p031", "maximum", ["list", "int"], [[1n, 0n], 1n]],
    ["p032", "maximum", ["list", "int"], [[-1n], 1n]],
    ["p033", "maximum", ["list", "int"], [[-5n], 1n]],
    ["p034", "maximum", ["list", "int"], [[49n], 1n]]
]);
