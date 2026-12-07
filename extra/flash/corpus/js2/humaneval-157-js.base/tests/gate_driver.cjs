// canary: sprint-corpus-01556db2-70d8-42d2-9bff-580a48e39d9b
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
    ["p000", "right_angle_triangle", "bool", [3n, 4n, 5n]],
    ["p001", "right_angle_triangle", "bool", [1n, 2n, 3n]],
    ["p002", "right_angle_triangle", "bool", [10n, 6n, 8n]],
    ["p003", "right_angle_triangle", "bool", [2n, 2n, 2n]],
    ["p004", "right_angle_triangle", "bool", [7n, 24n, 25n]],
    ["p005", "right_angle_triangle", "bool", [10n, 5n, 7n]],
    ["p006", "right_angle_triangle", "bool", [5n, 12n, 13n]],
    ["p007", "right_angle_triangle", "bool", [15n, 8n, 17n]],
    ["p008", "right_angle_triangle", "bool", [48n, 55n, 73n]],
    ["p009", "right_angle_triangle", "bool", [1n, 1n, 1n]],
    ["p010", "right_angle_triangle", "bool", [2n, 2n, 10n]],
    ["p011", "right_angle_triangle", "bool", [5n, 3n, 4n]],
    ["p012", "right_angle_triangle", "bool", [4n, 5n, 3n]],
    ["p013", "right_angle_triangle", "bool", [6n, 8n, 10n]],
    ["p014", "right_angle_triangle", "bool", [4n, 7n, 8n]],
    ["p015", "right_angle_triangle", "bool", [3n, 5n, 6n]],
    ["p016", "right_angle_triangle", "bool", [3n, 4n, 6n]],
    ["p017", "right_angle_triangle", "bool", [5n, 4n, 8n]],
    ["p018", "right_angle_triangle", "bool", [3n, 5n, 3n]],
    ["p019", "right_angle_triangle", "bool", [3n, 8n, 7n]],
    ["p020", "right_angle_triangle", "bool", [3n, 4n, 3n]],
    ["p021", "right_angle_triangle", "bool", [5n, 5n, 5n]],
    ["p022", "right_angle_triangle", "bool", [5n, 6n, 6n]],
    ["p023", "right_angle_triangle", "bool", [1n, 1n, 2n]],
    ["p024", "right_angle_triangle", "bool", [3n, 4n, 7n]],
    ["p025", "right_angle_triangle", "bool", [1n, 2n, 1n]],
    ["p026", "right_angle_triangle", "bool", [2n, 1n, 1n]],
    ["p027", "right_angle_triangle", "bool", [2n, 2n, 5n]],
    ["p028", "right_angle_triangle", "bool", [1n, 8n, 2n]],
    ["p029", "right_angle_triangle", "bool", [8n, 8n, 8n]],
    ["p030", "right_angle_triangle", "bool", [9n, 12n, 15n]],
    ["p031", "right_angle_triangle", "bool", [7n, 9n, 12n]],
    ["p032", "right_angle_triangle", "bool", [8n, 15n, 17n]],
    ["p033", "right_angle_triangle", "bool", [5n, 13n, 12n]],
    ["p034", "right_angle_triangle", "bool", [6n, 8n, 13n]]
]);
