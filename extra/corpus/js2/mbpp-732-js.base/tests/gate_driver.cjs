// canary: sprint-corpus-9116bc21-78c1-4b33-9c90-60fecc392e7b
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
    ["p000", "replace_specialchar", "string", ["Python language, Programming language."]],
    ["p001", "replace_specialchar", "string", ["a b c,d e f"]],
    ["p002", "replace_specialchar", "string", ["ram reshma,ram rahim"]],
    ["p003", "replace_specialchar", "string", [""]],
    ["p004", "replace_specialchar", "string", ["c"]],
    ["p005", "replace_specialchar", "string", ["It"]],
    ["p006", "replace_specialchar", "string", ["is"]],
    ["p007", "replace_specialchar", "string", ["No"]],
    ["p008", "replace_specialchar", "string", ["..."]],
    ["p009", "replace_specialchar", "string", ["5.6"]],
    ["p010", "replace_specialchar", "string", ["has"]],
    ["p011", "replace_specialchar", "string", ["and"]],
    ["p012", "replace_specialchar", "string", ["1.2"]],
    ["p013", "replace_specialchar", "string", ["dot."]],
    ["p014", "replace_specialchar", "string", ["This"]],
    ["p015", "replace_specialchar", "string", ["cond"]],
    ["p016", "replace_specialchar", "string", ["VWtW"]],
    ["p017", "replace_specialchar", "string", ["1,2d"]],
    ["p018", "replace_specialchar", "string", ["...."]],
    ["p019", "replace_specialchar", "string", ["55.6"]],
    ["p020", "replace_specialchar", "string", ["coma"]],
    ["p021", "replace_specialchar", "string", ["coond"]],
    ["p022", "replace_specialchar", "string", ["comma"]],
    ["p023", "replace_specialchar", "string", ["3,5.6"]],
    ["p024", "replace_specialchar", "string", ["TThis"]],
    ["p025", "replace_specialchar", "string", ["3,545"]],
    ["p026", "replace_specialchar", "string", ["VWWtW"]]
]);
