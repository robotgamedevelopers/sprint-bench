// canary: sprint-corpus-2a5a6ef2-dc02-4ed9-9e34-12f6238a47bf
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
    ["p000", "string_to_list", ["list", "string"], ["python programming"]],
    ["p001", "string_to_list", ["list", "string"], ["lists tuples strings"]],
    ["p002", "string_to_list", ["list", "string"], ["write a program"]],
    ["p003", "string_to_list", ["list", "string"], [""]],
    ["p004", "string_to_list", ["list", "string"], ["l"]],
    ["p005", "string_to_list", ["list", "string"], ["My"]],
    ["p006", "string_to_list", ["list", "string"], ["56"]],
    ["p007", "string_to_list", ["list", "string"], ["is"]],
    ["p008", "string_to_list", ["list", "string"], ["te"]],
    ["p009", "string_to_list", ["list", "string"], ["st"]],
    ["p010", "string_to_list", ["list", "string"], ["tt"]],
    ["p011", "string_to_list", ["list", "string"], ["1234"]],
    ["p012", "string_to_list", ["list", "string"], ["5678"]],
    ["p013", "string_to_list", ["list", "string"], ["prog"]],
    ["p014", "string_to_list", ["list", "string"], ["gvZn"]],
    ["p015", "string_to_list", ["list", "string"], ["prol"]],
    ["p016", "string_to_list", ["list", "string"], ["12314"]],
    ["p017", "string_to_list", ["list", "string"], ["56678"]],
    ["p018", "string_to_list", ["list", "string"], ["porog"]],
    ["p019", "string_to_list", ["list", "string"], ["propg"]],
    ["p020", "string_to_list", ["list", "string"], ["python"]],
    ["p021", "string_to_list", ["list", "string"], ["Python"]],
    ["p022", "string_to_list", ["list", "string"], ["peMsMC"]],
    ["p023", "string_to_list", ["list", "string"], ["192314"]],
    ["p024", "string_to_list", ["list", "string"], ["lanage"]],
    ["p025", "string_to_list", ["list", "string"], ["favorit"]],
    ["p026", "string_to_list", ["list", "string"], ["556is78"]]
]);
