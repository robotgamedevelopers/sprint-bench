// canary: sprint-corpus-5d6d5985-47e7-40d5-95c4-fe932071d331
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
    ["p000", "text_match_wordz", "bool", ["pythonz."]],
    ["p001", "text_match_wordz", "bool", ["xyz."]],
    ["p002", "text_match_wordz", "bool", ["  lang  ."]],
    ["p003", "text_match_wordz", "bool", [""]],
    ["p004", "text_match_wordz", "bool", ["z"]],
    ["p005", "text_match_wordz", "bool", ["x"]],
    ["p006", "text_match_wordz", "bool", ["*z"]],
    ["p007", "text_match_wordz", "bool", ["n"]],
    ["p008", "text_match_wordz", "bool", ["*"]],
    ["p009", "text_match_wordz", "bool", ["xz"]],
    ["p010", "text_match_wordz", "bool", ["zz"]],
    ["p011", "text_match_wordz", "bool", ["l"]],
    ["p012", "text_match_wordz", "bool", ["*z@"]],
    ["p013", "text_match_wordz", "bool", ["**z"]],
    ["p014", "text_match_wordz", "bool", ["*@"]],
    ["p015", "text_match_wordz", "bool", ["*zz"]],
    ["p016", "text_match_wordz", "bool", ["zzz"]],
    ["p017", "text_match_wordz", "bool", ["**z@"]],
    ["p018", "text_match_wordz", "bool", ["z*z@"]],
    ["p019", "text_match_wordz", "bool", ["*@@"]],
    ["p020", "text_match_wordz", "bool", ["z x z"]],
    ["p021", "text_match_wordz", "bool", ["**zz@"]],
    ["p022", "text_match_wordz", "bool", ["***z@"]],
    ["p023", "text_match_wordz", "bool", ["z*zz@"]],
    ["p024", "text_match_wordz", "bool", ["*@*z@"]],
    ["p025", "text_match_wordz", "bool", ["***@"]],
    ["p026", "text_match_wordz", "bool", ["z**z@"]]
]);
