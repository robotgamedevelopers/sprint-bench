// canary: sprint-corpus-fe2a1ab9-50d0-433e-912a-86df9823ad1a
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
    ["p000", "odd_num_sum", "int", [2n]],
    ["p001", "odd_num_sum", "int", [3n]],
    ["p002", "odd_num_sum", "int", [4n]],
    ["p003", "odd_num_sum", "int", [1n]],
    ["p004", "odd_num_sum", "int", [5n]],
    ["p005", "odd_num_sum", "int", [6n]],
    ["p006", "odd_num_sum", "int", [7n]],
    ["p007", "odd_num_sum", "int", [8n]],
    ["p008", "odd_num_sum", "int", [9n]],
    ["p009", "odd_num_sum", "int", [10n]],
    ["p010", "odd_num_sum", "int", [11n]],
    ["p011", "odd_num_sum", "int", [12n]],
    ["p012", "odd_num_sum", "int", [18n]],
    ["p013", "odd_num_sum", "int", [17n]],
    ["p014", "odd_num_sum", "int", [16n]],
    ["p015", "odd_num_sum", "int", [15n]],
    ["p016", "odd_num_sum", "int", [13n]],
    ["p017", "odd_num_sum", "int", [14n]],
    ["p018", "odd_num_sum", "int", [19n]],
    ["p019", "odd_num_sum", "int", [30n]],
    ["p020", "odd_num_sum", "int", [29n]],
    ["p021", "odd_num_sum", "int", [28n]],
    ["p022", "odd_num_sum", "int", [31n]],
    ["p023", "odd_num_sum", "int", [20n]],
    ["p024", "odd_num_sum", "int", [27n]],
    ["p025", "odd_num_sum", "int", [21n]],
    ["p026", "odd_num_sum", "int", [26n]]
]);
