// canary: sprint-corpus-3351172f-30ea-4bff-9564-548a5e3fdb52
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
    ["p000", "dog_age", "int", [12n]],
    ["p001", "dog_age", "int", [15n]],
    ["p002", "dog_age", "int", [24n]],
    ["p003", "dog_age", "int", [3n]],
    ["p004", "dog_age", "int", [4n]],
    ["p005", "dog_age", "int", [5n]],
    ["p006", "dog_age", "int", [6n]],
    ["p007", "dog_age", "int", [7n]],
    ["p008", "dog_age", "int", [8n]],
    ["p009", "dog_age", "int", [9n]],
    ["p010", "dog_age", "int", [21n]],
    ["p011", "dog_age", "int", [20n]],
    ["p012", "dog_age", "int", [19n]],
    ["p013", "dog_age", "int", [18n]],
    ["p014", "dog_age", "int", [17n]],
    ["p015", "dog_age", "int", [16n]],
    ["p016", "dog_age", "int", [10n]],
    ["p017", "dog_age", "int", [11n]],
    ["p018", "dog_age", "int", [30n]],
    ["p019", "dog_age", "int", [29n]],
    ["p020", "dog_age", "int", [99n]],
    ["p021", "dog_age", "int", [28n]],
    ["p022", "dog_age", "int", [98n]],
    ["p023", "dog_age", "int", [27n]],
    ["p024", "dog_age", "int", [26n]],
    ["p025", "dog_age", "int", [97n]],
    ["p026", "dog_age", "int", [25n]]
]);
