// canary: sprint-corpus-0f0fab31-29fa-416d-94e3-8e865a945ffa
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
    ["p001", "allocate_cubicles", ["list", "int"], [[65n, 1n, 56n]]],
    ["p002", "allocate_cubicles", ["list", "int"], [[5n, 6n, 18n, 56n, 18n, 8n, 1n]]],
    ["p003", "allocate_cubicles", ["list", "int"], [[]]],
    ["p004", "allocate_cubicles", ["list", "int"], [[5n]]],
    ["p005", "allocate_cubicles", ["list", "int"], [[3n, 3n, 3n, 3n, 3n]]],
    ["p006", "allocate_cubicles", ["list", "int"], [[3n, 1n]]],
    ["p007", "allocate_cubicles", ["list", "int"], [[5n, 5n, 6n, 18n, 56n, 18n, 8n, 1n, 1n]]],
    ["p008", "allocate_cubicles", ["list", "int"], [[5n, 6n, 18n, 56n, 18n, 8n, 1n]]],
    ["p009", "allocate_cubicles", ["list", "int"], [[52n, 7n, 26n, 29n, 54n, 17n, 22n, 29n, 29n, 36n, 2n, 31n, 44n, 25n, 47n, 30n, 44n, 47n, 59n, 30n]]],
    ["p010", "allocate_cubicles", ["list", "int"], [[38n, 21n, 19n, 2n, 25n, 62n, 40n, 50n, 12n, 8n, 33n, 47n, 5n, 37n, 59n, 30n, 60n, 4n, 35n, 63n, 7n, 53n, 13n, 24n, 16n, 6n, 10n, 11n, 20n, 18n, 43n, 46n, 32n, 9n, 26n, 36n, 28n, 44n, 65n, 45n, 56n, 15n, 58n, 49n, 51n, 3n, 22n, 39n, 31n, 52n]]],
    ["p011", "allocate_cubicles", ["list", "int"], [[5n, 17n, 23n, 3n, 18n, 43n, 59n, 62n, 13n, 48n, 54n, 40n, 21n, 18n, 2n, 7n, 21n, 35n, 13n, 27n, 42n, 21n, 38n, 13n, 60n, 13n, 65n, 52n, 38n, 14n, 59n, 63n, 51n, 4n, 31n, 13n, 19n, 42n, 27n, 65n, 1n, 34n, 32n, 46n, 13n, 4n, 29n, 46n, 11n, 56n]]],
    ["p012", "allocate_cubicles", ["list", "int"], [[21n, 12n, 54n, 50n, 51n, 4n, 9n, 7n, 4n, 11n, 33n, 35n, 42n, 56n, 4n, 43n, 42n, 33n, 64n, 55n, 55n, 3n, 5n, 8n, 53n, 44n, 3n, 2n, 49n, 1n, 23n, 65n, 29n, 33n, 47n, 57n, 65n, 57n, 22n, 48n, 30n, 42n, 64n, 55n, 3n, 14n, 55n, 41n, 60n, 45n, 56n, 58n, 13n, 33n, 39n, 1n, 42n, 40n, 44n, 36n, 28n, 47n, 6n, 52n, 65n, 8n, 17n, 47n, 54n, 54n, 4n, 24n, 41n, 1n, 23n, 37n, 65n, 13n, 30n, 26n, 48n, 29n, 28n, 34n, 55n, 62n, 58n, 52n, 28n, 12n, 15n, 10n, 45n, 29n, 19n, 46n, 11n]]]
]);
