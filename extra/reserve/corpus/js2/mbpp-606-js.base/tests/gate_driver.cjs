// canary: sprint-corpus-d74b618e-0f2c-4be9-93fd-b62e5a744ba1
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
    ["p000", "radian_degree", "float", [90n]],
    ["p001", "radian_degree", "float", [60n]],
    ["p002", "radian_degree", "float", [120n]],
    ["p003", "radian_degree", "float", [0n]],
    ["p004", "radian_degree", "float", [88n]],
    ["p005", "radian_degree", "float", [44n]],
    ["p006", "radian_degree", "float", [-88n]],
    ["p007", "radian_degree", "float", [87n]],
    ["p008", "radian_degree", "float", [32n]],
    ["p009", "radian_degree", "float", [-261n]],
    ["p010", "radian_degree", "float", [31n]],
    ["p011", "radian_degree", "float", [86n]],
    ["p012", "radian_degree", "float", [89n]],
    ["p013", "radian_degree", "float", [85n]],
    ["p014", "radian_degree", "float", [43n]],
    ["p015", "radian_degree", "float", [18n]],
    ["p016", "radian_degree", "float", [-82n]],
    ["p017", "radian_degree", "float", [29n]],
    ["p018", "radian_degree", "float", [42n]],
    ["p019", "radian_degree", "float", [9n]],
    ["p020", "radian_degree", "float", [28n]],
    ["p021", "radian_degree", "float", [63n]],
    ["p022", "radian_degree", "float", [91n]],
    ["p023", "radian_degree", "float", [62n]],
    ["p024", "radian_degree", "float", [-270n]],
    ["p025", "radian_degree", "float", [-92n]],
    ["p026", "radian_degree", "float", [-179n]]
]);
