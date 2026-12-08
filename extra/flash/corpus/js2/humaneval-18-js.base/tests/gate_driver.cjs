// canary: sprint-corpus-8f656b1d-2936-4f13-9f46-c387523fb5d2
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
    ["p000", "how_many_times", "int", ["", "x"]],
    ["p001", "how_many_times", "int", ["xyxyxyx", "x"]],
    ["p002", "how_many_times", "int", ["cacacacac", "cac"]],
    ["p003", "how_many_times", "int", ["john doe", "john"]],
    ["p004", "how_many_times", "int", ["e", "e"]],
    ["p005", "how_many_times", "int", ["b", "b"]],
    ["p006", "how_many_times", "int", ["x", "x"]],
    ["p007", "how_many_times", "int", ["x", "y"]],
    ["p008", "how_many_times", "int", [" ", " "]],
    ["p009", "how_many_times", "int", ["p", "p"]],
    ["p010", "how_many_times", "int", ["", "xyz"]],
    ["p011", "how_many_times", "int", ["o", "of"]],
    ["p012", "how_many_times", "int", ["bb", "bb"]],
    ["p013", "how_many_times", "int", ["zz", "zz"]],
    ["p014", "how_many_times", "int", ["eg", "eg"]],
    ["p015", "how_many_times", "int", ["zzz", "z"]],
    ["p016", "how_many_times", "int", ["ap", "of"]],
    ["p017", "how_many_times", "int", ["c", "cac"]],
    ["p018", "how_many_times", "int", ["b", "cac"]],
    ["p019", "how_many_times", "int", ["ba", "ba"]],
    ["p020", "how_many_times", "int", ["dol", "a"]],
    ["p021", "how_many_times", "int", ["AA", "AA"]],
    ["p022", "how_many_times", "int", ["ab", "ba"]],
    ["p023", "how_many_times", "int", ["ap", "ap"]],
    ["p024", "how_many_times", "int", ["of", "of"]],
    ["p025", "how_many_times", "int", ["ba", "of"]],
    ["p026", "how_many_times", "int", ["ba", "an"]],
    ["p027", "how_many_times", "int", ["an", "an"]]
]);
