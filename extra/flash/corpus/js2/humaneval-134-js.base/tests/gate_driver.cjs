// canary: sprint-corpus-015f0f0c-93ef-41a1-992d-ca381966622b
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
    ["p000", "check_if_last_char_is_a_letter", "bool", ["apple"]],
    ["p001", "check_if_last_char_is_a_letter", "bool", ["apple pi e"]],
    ["p002", "check_if_last_char_is_a_letter", "bool", ["eeeee"]],
    ["p003", "check_if_last_char_is_a_letter", "bool", ["A"]],
    ["p004", "check_if_last_char_is_a_letter", "bool", ["Pumpkin pie "]],
    ["p005", "check_if_last_char_is_a_letter", "bool", ["Pumpkin pie 1"]],
    ["p006", "check_if_last_char_is_a_letter", "bool", [""]],
    ["p007", "check_if_last_char_is_a_letter", "bool", ["eeeee e "]],
    ["p008", "check_if_last_char_is_a_letter", "bool", ["apple pie"]],
    ["p009", "check_if_last_char_is_a_letter", "bool", ["apple pi e "]],
    ["p010", "check_if_last_char_is_a_letter", "bool", ["p"]],
    ["p011", "check_if_last_char_is_a_letter", "bool", ["a"]],
    ["p012", "check_if_last_char_is_a_letter", "bool", ["n"]],
    ["p013", "check_if_last_char_is_a_letter", "bool", ["d"]],
    ["p014", "check_if_last_char_is_a_letter", "bool", ["t"]],
    ["p015", "check_if_last_char_is_a_letter", "bool", ["i"]],
    ["p016", "check_if_last_char_is_a_letter", "bool", ["Z"]],
    ["p017", "check_if_last_char_is_a_letter", "bool", ["e"]],
    ["p018", "check_if_last_char_is_a_letter", "bool", ["!"]],
    ["p019", "check_if_last_char_is_a_letter", "bool", ["."]],
    ["p020", "check_if_last_char_is_a_letter", "bool", [" "]],
    ["p021", "check_if_last_char_is_a_letter", "bool", ["1"]],
    ["p022", "check_if_last_char_is_a_letter", "bool", ["12"]],
    ["p023", "check_if_last_char_is_a_letter", "bool", ["21"]],
    ["p024", "check_if_last_char_is_a_letter", "bool", ["pi"]],
    ["p025", "check_if_last_char_is_a_letter", "bool", ["ap"]],
    ["p026", "check_if_last_char_is_a_letter", "bool", ["ff"]],
    ["p027", "check_if_last_char_is_a_letter", "bool", ["or"]],
    ["p028", "check_if_last_char_is_a_letter", "bool", ["ee"]],
    ["p029", "check_if_last_char_is_a_letter", "bool", ["jl"]],
    ["p030", "check_if_last_char_is_a_letter", "bool", ["id"]],
    ["p031", "check_if_last_char_is_a_letter", "bool", ["it"]],
    ["p032", "check_if_last_char_is_a_letter", "bool", ["t?"]],
    ["p033", "check_if_last_char_is_a_letter", "bool", ["pp"]]
]);
