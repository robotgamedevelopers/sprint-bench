// canary: sprint-corpus-8bf91678-b583-4d94-9ae9-23ae56f37d71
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
    ["p000", "is_lower", "string", ["InValid"]],
    ["p001", "is_lower", "string", ["TruE"]],
    ["p002", "is_lower", "string", ["SenTenCE"]],
    ["p003", "is_lower", "string", [""]],
    ["p004", "is_lower", "string", ["X"]],
    ["p005", "is_lower", "string", ["C"]],
    ["p006", "is_lower", "string", ["g"]],
    ["p007", "is_lower", "string", ["SE"]],
    ["p008", "is_lower", "string", ["oa"]],
    ["p009", "is_lower", "string", ["123"]],
    ["p010", "is_lower", "string", ["oaa"]],
    ["p011", "is_lower", "string", ["SSE"]],
    ["p012", "is_lower", "string", ["Tre"]],
    ["p013", "is_lower", "string", ["True"]],
    ["p014", "is_lower", "string", ["1123"]],
    ["p015", "is_lower", "string", ["CASE"]],
    ["p016", "is_lower", "string", ["FALSE"]],
    ["p017", "is_lower", "string", ["11123"]],
    ["p018", "is_lower", "string", ["extra"]],
    ["p019", "is_lower", "string", ["Trrue"]],
    ["p020", "is_lower", "string", ["LOWER"]],
    ["p021", "is_lower", "string", ["CASCE"]],
    ["p022", "is_lower", "string", ["CAROE"]],
    ["p023", "is_lower", "string", ["Trueg"]],
    ["p024", "is_lower", "string", ["StRiNg"]],
    ["p025", "is_lower", "string", ["spaces"]],
    ["p026", "is_lower", "string", ["exxtra"]]
]);
