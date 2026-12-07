// canary: sprint-corpus-f88b2e61-fe5e-4eb5-93ee-ff579a78a79d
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
    ["p000", "min_k", ["list", ["tuple", "string", "int"]], [[["Manjeet", 10n], ["Akshat", 4n], ["Akash", 2n], ["Nikhil", 8n]], 2n]],
    ["p001", "min_k", ["list", ["tuple", "string", "int"]], [[["Sanjeev", 11n], ["Angat", 5n], ["Akash", 3n], ["Nepin", 9n]], 3n]],
    ["p002", "min_k", ["list", ["tuple", "string", "int"]], [[["tanmay", 14n], ["Amer", 11n], ["Ayesha", 9n], ["SKD", 16n]], 1n]],
    ["p003", "min_k", ["list", ["tuple", "string", "int"]], [[], 0n]],
    ["p004", "min_k", ["list", ["tuple", "string", "int"]], [[], -1n]],
    ["p005", "min_k", ["list", ["tuple", "string", "int"]], [[], -5n]],
    ["p006", "min_k", ["list", ["tuple", "string", "int"]], [[["John", 20n]], 0n]],
    ["p007", "min_k", ["list", ["tuple", "string", "int"]], [[["John", 20n]], -1n]],
    ["p008", "min_k", ["list", ["tuple", "string", "int"]], [[["John", 20n]], 1n]],
    ["p009", "min_k", ["list", ["tuple", "string", "int"]], [[["John", 20n], ["John", 20n]], 0n]],
    ["p010", "min_k", ["list", ["tuple", "string", "int"]], [[["John", 20n], ["John", 20n]], -2n]],
    ["p011", "min_k", ["list", ["tuple", "string", "int"]], [[["John", 20n], ["John", 20n]], -3n]],
    ["p012", "min_k", ["list", ["tuple", "string", "int"]], [[["John", -4n], ["John", 20n]], -5n]],
    ["p013", "min_k", ["list", ["tuple", "string", "int"]], [[["John", 20n], ["John", 20n]], 1n]],
    ["p014", "min_k", ["list", ["tuple", "string", "int"]], [[["John", -2n], ["John", 20n]], 1n]],
    ["p015", "min_k", ["list", ["tuple", "string", "int"]], [[["John", 20n], ["John", 20n]], -1n]],
    ["p016", "min_k", ["list", ["tuple", "string", "int"]], [[["John", -4n], ["John", 20n]], -1n]],
    ["p017", "min_k", ["list", ["tuple", "string", "int"]], [[["John", -4n], ["John", 20n], ["John", 20n]], -5n]],
    ["p018", "min_k", ["list", ["tuple", "string", "int"]], [[["John", 20n], ["John", 20n], ["John", 20n]], 1n]],
    ["p019", "min_k", ["list", ["tuple", "string", "int"]], [[["John", 20n], ["John", 20n]], 2n]],
    ["p020", "min_k", ["list", ["tuple", "string", "int"]], [[["John", 20n], ["John", 20n], ["John", 20n]], -2n]],
    ["p021", "min_k", ["list", ["tuple", "string", "int"]], [[["John", 20n], ["John", 20n], ["John", 20n], ["John", 20n]], -5n]],
    ["p022", "min_k", ["list", ["tuple", "string", "int"]], [[["Manjeet", 10n], ["Akshat", 10n], ["Akash", 10n], ["Nikhil", 10n]], 0n]],
    ["p023", "min_k", ["list", ["tuple", "string", "int"]], [[["Manjeet", 10n], ["Akshat", 10n], ["Akash", 10n], ["Nikhil", 10n]], -4n]],
    ["p024", "min_k", ["list", ["tuple", "string", "int"]], [[["John", 20n], ["John", 20n], ["John", 20n], ["John", 20n]], 1n]],
    ["p025", "min_k", ["list", ["tuple", "string", "int"]], [[["John", 20n], ["John", 20n], ["John", 20n]], 2n]],
    ["p026", "min_k", ["list", ["tuple", "string", "int"]], [[["John", 20n], ["John", 20n], ["John", 20n]], -1n]]
]);
