// canary: sprint-corpus-0c5393f9-4167-427a-9b58-44e8428c66f3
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
    ["p000", "prime_length", "bool", ["Hello"]],
    ["p001", "prime_length", "bool", ["abcdcba"]],
    ["p002", "prime_length", "bool", ["kittens"]],
    ["p003", "prime_length", "bool", ["orange"]],
    ["p004", "prime_length", "bool", ["wow"]],
    ["p005", "prime_length", "bool", ["world"]],
    ["p006", "prime_length", "bool", ["MadaM"]],
    ["p007", "prime_length", "bool", ["Wow"]],
    ["p008", "prime_length", "bool", [""]],
    ["p009", "prime_length", "bool", ["HI"]],
    ["p010", "prime_length", "bool", ["go"]],
    ["p011", "prime_length", "bool", ["gogo"]],
    ["p012", "prime_length", "bool", ["aaaaaaaaaaaaaaa"]],
    ["p013", "prime_length", "bool", ["Madam"]],
    ["p014", "prime_length", "bool", ["M"]],
    ["p015", "prime_length", "bool", ["0"]],
    ["p016", "prime_length", "bool", ["a"]],
    ["p017", "prime_length", "bool", ["ab"]],
    ["p018", "prime_length", "bool", ["Z"]],
    ["p019", "prime_length", "bool", ["pZ"]],
    ["p020", "prime_length", "bool", ["aa"]],
    ["p021", "prime_length", "bool", ["p"]],
    ["p022", "prime_length", "bool", ["x"]],
    ["p023", "prime_length", "bool", ["dD"]],
    ["p024", "prime_length", "bool", ["ss"]],
    ["p025", "prime_length", "bool", ["he"]],
    ["p026", "prime_length", "bool", ["C"]],
    ["p027", "prime_length", "bool", ["W"]],
    ["p028", "prime_length", "bool", ["is"]],
    ["p029", "prime_length", "bool", ["qu"]],
    ["p030", "prime_length", "bool", ["cO"]],
    ["p031", "prime_length", "bool", ["b"]],
    ["p032", "prime_length", "bool", ["eD"]],
    ["p033", "prime_length", "bool", [" "]],
    ["p034", "prime_length", "bool", ["A"]],
    ["p035", "prime_length", "bool", ["g"]],
    ["p036", "prime_length", "bool", ["y"]],
    ["p037", "prime_length", "bool", ["ma"]],
    ["p038", "prime_length", "bool", ["i"]],
    ["p039", "prime_length", "bool", ["ii"]]
]);
