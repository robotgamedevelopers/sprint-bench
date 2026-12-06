// canary: sprint-corpus-f2b752e6-87da-49bd-993f-a6c4e958260c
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
    ["p000", "text_starta_endb", "bool", ["aabbbb"]],
    ["p001", "text_starta_endb", "bool", ["aabAbbbc"]],
    ["p002", "text_starta_endb", "bool", ["accddbbjjj"]],
    ["p003", "text_starta_endb", "bool", [""]],
    ["p004", "text_starta_endb", "bool", ["ab"]],
    ["p005", "text_starta_endb", "bool", ["a"]],
    ["p006", "text_starta_endb", "bool", ["b"]],
    ["p007", "text_starta_endb", "bool", ["aab"]],
    ["p008", "text_starta_endb", "bool", ["aabb"]],
    ["p009", "text_starta_endb", "bool", ["aaab"]],
    ["p010", "text_starta_endb", "bool", ["aSLQ"]],
    ["p011", "text_starta_endb", "bool", ["LaSL"]],
    ["p012", "text_starta_endb", "bool", ["aaaaab"]],
    ["p013", "text_starta_endb", "bool", ["xyz123"]],
    ["p014", "text_starta_endb", "bool", ["aBXbdk"]],
    ["p015", "text_starta_endb", "bool", ["aabbabb"]],
    ["p016", "text_starta_endb", "bool", ["aabaabbb"]],
    ["p017", "text_starta_endb", "bool", ["aBXbdUk"]],
    ["p018", "text_starta_endb", "bool", ["zAxZKNA"]],
    ["p019", "text_starta_endb", "bool", ["axyz123bb"]],
    ["p020", "text_starta_endb", "bool", ["aBXGdUCk"]],
    ["p021", "text_starta_endb", "bool", ["ababaabbb"]],
    ["p022", "text_starta_endb", "bool", ["aabaaabbb"]],
    ["p023", "text_starta_endb", "bool", ["axyxz123bb"]],
    ["p024", "text_starta_endb", "bool", ["xaabbyz123"]],
    ["p025", "text_starta_endb", "bool", ["xaabbyz1323"]],
    ["p026", "text_starta_endb", "bool", ["xaabbyz1z23"]]
]);
