// canary: sprint-corpus-8eea5717-2de9-40ed-9d33-2f96e28046af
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
    ["p000", "set_left_most_unset_bit", "int", [10n]],
    ["p001", "set_left_most_unset_bit", "int", [12n]],
    ["p002", "set_left_most_unset_bit", "int", [15n]],
    ["p003", "set_left_most_unset_bit", "int", [1n]],
    ["p004", "set_left_most_unset_bit", "int", [3n]],
    ["p005", "set_left_most_unset_bit", "int", [5n]],
    ["p006", "set_left_most_unset_bit", "int", [7n]],
    ["p007", "set_left_most_unset_bit", "int", [0n]],
    ["p008", "set_left_most_unset_bit", "int", [2n]],
    ["p009", "set_left_most_unset_bit", "int", [6n]],
    ["p010", "set_left_most_unset_bit", "int", [4n]],
    ["p011", "set_left_most_unset_bit", "int", [9n]],
    ["p012", "set_left_most_unset_bit", "int", [8n]],
    ["p013", "set_left_most_unset_bit", "int", [67n]],
    ["p014", "set_left_most_unset_bit", "int", [11n]],
    ["p015", "set_left_most_unset_bit", "int", [31n]],
    ["p016", "set_left_most_unset_bit", "int", [66n]],
    ["p017", "set_left_most_unset_bit", "int", [28n]],
    ["p018", "set_left_most_unset_bit", "int", [29n]],
    ["p019", "set_left_most_unset_bit", "int", [30n]],
    ["p020", "set_left_most_unset_bit", "int", [32n]],
    ["p021", "set_left_most_unset_bit", "int", [33n]],
    ["p022", "set_left_most_unset_bit", "int", [46n]],
    ["p023", "set_left_most_unset_bit", "int", [47n]],
    ["p024", "set_left_most_unset_bit", "int", [49n]],
    ["p025", "set_left_most_unset_bit", "int", [27n]],
    ["p026", "set_left_most_unset_bit", "int", [50n]]
]);
