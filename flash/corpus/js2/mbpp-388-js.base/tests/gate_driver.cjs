// canary: sprint-corpus-11387dd8-902a-4250-96a4-6ce8a8ca4099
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
    ["p000", "highest_power_of_2", "int", [10n]],
    ["p001", "highest_power_of_2", "int", [19n]],
    ["p002", "highest_power_of_2", "int", [32n]],
    ["p003", "highest_power_of_2", "int", [1n]],
    ["p004", "highest_power_of_2", "int", [2n]],
    ["p005", "highest_power_of_2", "int", [4n]],
    ["p006", "highest_power_of_2", "int", [3n]],
    ["p007", "highest_power_of_2", "int", [9n]],
    ["p008", "highest_power_of_2", "int", [8n]],
    ["p009", "highest_power_of_2", "int", [7n]],
    ["p010", "highest_power_of_2", "int", [5n]],
    ["p011", "highest_power_of_2", "int", [6n]],
    ["p012", "highest_power_of_2", "int", [11n]],
    ["p013", "highest_power_of_2", "int", [12n]],
    ["p014", "highest_power_of_2", "int", [13n]],
    ["p015", "highest_power_of_2", "int", [14n]],
    ["p016", "highest_power_of_2", "int", [15n]],
    ["p017", "highest_power_of_2", "int", [40n]],
    ["p018", "highest_power_of_2", "int", [39n]],
    ["p019", "highest_power_of_2", "int", [42n]],
    ["p020", "highest_power_of_2", "int", [38n]],
    ["p021", "highest_power_of_2", "int", [70n]],
    ["p022", "highest_power_of_2", "int", [37n]],
    ["p023", "highest_power_of_2", "int", [69n]],
    ["p024", "highest_power_of_2", "int", [36n]],
    ["p025", "highest_power_of_2", "int", [35n]],
    ["p026", "highest_power_of_2", "int", [34n]]
]);
