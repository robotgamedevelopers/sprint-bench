// canary: sprint-corpus-1f70e271-0180-4a15-9e4b-75cbfeb6964c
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
    ["p000", "words_string", ["list", "string"], ["Hi, my name is John"]],
    ["p001", "words_string", ["list", "string"], ["One, two, three, four, five, six"]],
    ["p002", "words_string", ["list", "string"], ["Hi, my name"]],
    ["p003", "words_string", ["list", "string"], ["One,, two, three, four, five, six,"]],
    ["p004", "words_string", ["list", "string"], [""]],
    ["p005", "words_string", ["list", "string"], ["ahmed     , gamal"]],
    ["p006", "words_string", ["list", "string"], [" "]],
    ["p007", "words_string", ["list", "string"], [","]],
    ["p008", "words_string", ["list", "string"], [",,"]],
    ["p009", "words_string", ["list", "string"], ["  "]],
    ["p010", "words_string", ["list", "string"], ["   "]],
    ["p011", "words_string", ["list", "string"], [",,,"]],
    ["p012", "words_string", ["list", "string"], [",,,,"]],
    ["p013", "words_string", ["list", "string"], ["B"]],
    ["p014", "words_string", ["list", "string"], ["H"]],
    ["p015", "words_string", ["list", "string"], ["s"]],
    ["p016", "words_string", ["list", "string"], ["i"]],
    ["p017", "words_string", ["list", "string"], ["o"]],
    ["p018", "words_string", ["list", "string"], ["n"]],
    ["p019", "words_string", ["list", "string"], ["?"]],
    ["p020", "words_string", ["list", "string"], ["e"]],
    ["p021", "words_string", ["list", "string"], ["b"]],
    ["p022", "words_string", ["list", "string"], ["h"]],
    ["p023", "words_string", ["list", "string"], ["y"]],
    ["p024", "words_string", ["list", "string"], ["a"]],
    ["p025", "words_string", ["list", "string"], ["m"]],
    ["p026", "words_string", ["list", "string"], ["d"]],
    ["p027", "words_string", ["list", "string"], ["S"]],
    ["p028", "words_string", ["list", "string"], ["A"]],
    ["p029", "words_string", ["list", "string"], ["r"]]
]);
