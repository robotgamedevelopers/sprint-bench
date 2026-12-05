// canary: sprint-corpus-41aa0f2b-ea0d-44b2-97a9-138c5ca78c71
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
    ["p000", "packet_header", ["list", "int"], [0n, 0n, 4294967295n]],
    ["p001", "packet_header", ["list", "int"], [255n, 0n, 0n]],
    ["p002", "packet_header", ["list", "int"], [256n, 0n, 4278255360n]],
    ["p003", "packet_header", ["list", "int"], [7n, 65535n, 3735928559n]],
    ["p004", "packet_header", ["list", "int"], [65535n, 255n, 4294967040n]],
    ["p005", "packet_header", ["list", "int"], [32768n, 32760n, 16777215n]],
    ["p006", "packet_header", ["list", "int"], [1n, 254n, 255n]],
    ["p007", "packet_header", ["list", "int"], [1000n, 999n, 4294902015n]]
]);
