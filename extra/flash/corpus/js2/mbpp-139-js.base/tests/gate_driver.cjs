// canary: sprint-corpus-146941a4-2ffa-4f57-99d3-19f10719e991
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
    ["p000", "circle_circumference", "float", [10n]],
    ["p001", "circle_circumference", "float", [5n]],
    ["p002", "circle_circumference", "float", [4n]],
    ["p003", "circle_circumference", "float", [82n]],
    ["p004", "circle_circumference", "float", [41n]],
    ["p005", "circle_circumference", "float", [87n]],
    ["p006", "circle_circumference", "float", [29n]],
    ["p007", "circle_circumference", "float", [58n]],
    ["p008", "circle_circumference", "float", [70n]],
    ["p009", "circle_circumference", "float", [3n]],
    ["p010", "circle_circumference", "float", [51n]],
    ["p011", "circle_circumference", "float", [50n]],
    ["p012", "circle_circumference", "float", [49n]],
    ["p013", "circle_circumference", "float", [52n]],
    ["p014", "circle_circumference", "float", [78n]],
    ["p015", "circle_circumference", "float", [15n]],
    ["p016", "circle_circumference", "float", [14n]],
    ["p017", "circle_circumference", "float", [53n]],
    ["p018", "circle_circumference", "float", [76n]],
    ["p019", "circle_circumference", "float", [80n]],
    ["p020", "circle_circumference", "float", [83n]],
    ["p021", "circle_circumference", "float", [43n]],
    ["p022", "circle_circumference", "float", [13n]],
    ["p023", "circle_circumference", "float", [85n]],
    ["p024", "circle_circumference", "float", [47n]],
    ["p025", "circle_circumference", "float", [84n]],
    ["p026", "circle_circumference", "float", [45n]]
]);
