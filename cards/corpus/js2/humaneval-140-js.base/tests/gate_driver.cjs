// canary: sprint-corpus-c159369a-90c9-42d1-9946-2f1243208981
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
    ["p000", "fix_spaces", "string", ["Example"]],
    ["p001", "fix_spaces", "string", ["Mudasir Hanif "]],
    ["p002", "fix_spaces", "string", ["Yellow Yellow  Dirty  Fellow"]],
    ["p003", "fix_spaces", "string", ["Exa   mple"]],
    ["p004", "fix_spaces", "string", ["   Exa 1 2 2 mple"]],
    ["p005", "fix_spaces", "string", [""]],
    ["p006", "fix_spaces", "string", ["2"]],
    ["p007", "fix_spaces", "string", ["1"]],
    ["p008", "fix_spaces", "string", ["E"]],
    ["p009", "fix_spaces", "string", ["R"]],
    ["p010", "fix_spaces", "string", ["s"]],
    ["p011", "fix_spaces", "string", ["3"]],
    ["p012", "fix_spaces", "string", ["h"]],
    ["p013", "fix_spaces", "string", ["T"]],
    ["p014", "fix_spaces", "string", ["n"]],
    ["p015", "fix_spaces", "string", [" "]],
    ["p016", "fix_spaces", "string", ["m"]],
    ["p017", "fix_spaces", "string", ["e"]],
    ["p018", "fix_spaces", "string", ["a"]],
    ["p019", "fix_spaces", "string", ["in"]],
    ["p020", "fix_spaces", "string", ["   "]],
    ["p021", "fix_spaces", "string", ["gs"]],
    ["p022", "fix_spaces", "string", ["  "]],
    ["p023", "fix_spaces", "string", ["11"]],
    ["p024", "fix_spaces", "string", ["wo"]],
    ["p025", "fix_spaces", "string", ["hh"]],
    ["p026", "fix_spaces", "string", ["hs"]],
    ["p027", "fix_spaces", "string", ["-E"]],
    ["p028", "fix_spaces", "string", ["ss"]]
]);
