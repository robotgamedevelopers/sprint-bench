// canary: sprint-corpus-23cb66b2-a8f8-4d3f-9277-790dd42d007c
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
    ["p001", "allow_requests", ["list", "bool"], [3n, 10000n, [0n, 1n, 1n, 1n], ["A", "A", "A", "A"]]],
    ["p002", "allow_requests", ["list", "bool"], [2n, 10000n, [0n, 0n, 0n, 9999n], ["A", "A", "A", "A"]]],
    ["p003", "allow_requests", ["list", "bool"], [2n, 10000n, [0n, 0n, 0n, 10000n], ["A", "A", "A", "A"]]],
    ["p004", "allow_requests", ["list", "bool"], [2n, 5000n, [0n, 1n, 1n, 5001n, 5001n, 5001n], ["key", "key", "key", "key", "key", "key"]]],
    ["p005", "allow_requests", ["list", "bool"], [1n, 100n, [42n, 43n, 43n, 43n, 143n, 143n], ["A", "A", "B", "B", "A", "B"]]],
    ["p006", "allow_requests", ["list", "bool"], [2n, 50n, [1000n, 1001n, 1001n, 2001n, 2001n, 2001n], ["X", "X", "X", "X", "X", "X"]]],
    ["p007", "allow_requests", ["list", "bool"], [1n, 10n, [0n, 0n, 10n, 10n, 20n, 20n, 30n, 30n, 40n, 40n, 50n, 50n], ["k", "k", "k", "k", "k", "k", "k", "k", "k", "k", "k", "k"]]],
    ["p008", "allow_requests", ["list", "bool"], [1n, 1000000000n, [0n, 0n, 1000000n, 1000000n, 1001000000n, 1001000000n], ["00000000-0000-0000-0000-000000000001", "00000000-0000-0000-0000-000000000001", "00000000-0000-0000-0000-000000000002", "00000000-0000-0000-0000-000000000002", "00000000-0000-0000-0000-000000000001", "00000000-0000-0000-0000-000000000002"]]],
    ["p009", "allow_requests", ["list", "bool"], [1n, 100n, [0n, 0n, 1n, 1n, 101n, 101n], ["42", "42", "84", "84", "42", "84"]]],
    ["p010", "allow_requests", ["list", "bool"], [2n, 50n, [0n, 0n, 0n, 1n, 1n, 1n, 51n, 51n], ["1", "1", "1", "2", "2", "2", "1", "2"]]]
]);
