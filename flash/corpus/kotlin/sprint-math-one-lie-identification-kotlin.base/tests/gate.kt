// canary: sprint-corpus-66791c14-723f-46c5-9e61-ba6d0abb0e94
package carddriver

import java.io.DataInputStream
import java.io.File
import java.util.Base64
import solution.`certifyIdentification` as solver0

private fun DataInputStream.text(): String = String(CharArray(readInt()) { readChar() })

private fun quote(s: String): String = buildString {
    append('"')
    for (c in s) when {
        c == '"' || c == '\\' -> { append('\\'); append(c) }
        c.code in 32..126 -> append(c)
        else -> { append("\\u"); append(c.code.toString(16).padStart(4, '0')) }
    }
    append('"')
}

// Check erased type arguments before reducing distinct Kotlin containers to JSON arrays.
private typealias Encoder = (Any?) -> String
private val longValue: Encoder = { (it as Long).toString() }
private val doubleValue: Encoder = {
    val number = it as Double
    check(number.isFinite()) { "non-finite result" }
    number.toString()
}
private val booleanValue: Encoder = { (it as Boolean).toString() }
private val stringValue: Encoder = { quote(it as String) }
private fun optionalValue(item: Encoder): Encoder = { v -> if (v == null) "null" else item(v) }
private fun listValue(item: Encoder): Encoder = { v -> (v as List<*>).joinToString(",", "[", "]", transform = item) }
private fun setValue(item: Encoder): Encoder = { v -> (v as Set<*>).joinToString(",", "[", "]", transform = item) }
private fun mapValue(item: Encoder): Encoder = { v ->
    (v as Map<*, *>).entries.joinToString(",", "{", "}") { quote(it.key as String) + ":" + item(it.value) }
}
private fun pairValue(first: Encoder, second: Encoder): Encoder = { v ->
    val pair = v as Pair<*, *>
    "[${first(pair.first)},${second(pair.second)}]"
}
private fun tripleValue(first: Encoder, second: Encoder, third: Encoder): Encoder = { v ->
    val triple = v as Triple<*, *, *>
    "[${first(triple.first)},${second(triple.second)},${third(triple.third)}]"
}

private val encode0 = listValue(longValue)

private fun call(fn: Int, input: DataInputStream): String {
    return when (fn) {
        0 -> {
            val result: List<Long> = solver0(input.readLong(), input.readLong(), List(input.readInt()) { input.readLong() }, List(input.readInt()) { input.readLong() })
            "{\"v\":" + encode0(result) + "}"
        }
        else -> error("unknown function index")
    }
}

fun main(argv: Array<String>) {
    val output = System.out
    System.setOut(System.err)
    File(argv.single()).useLines { lines ->
        for (line in lines.drop(1)) {
            val (id, fn, args) = line.split('\t', limit = 3)
            val input = DataInputStream(Base64.getDecoder().decode(args).inputStream())
            val answer = try {
                call(fn.toInt(), input)
            } catch (e: Throwable) {
                if (e is VirtualMachineError || e is ThreadDeath) throw e
                "{\"x\":" + quote(e.javaClass.name) + "}"
            }
            output.println("@@case $id $answer")
        }
    }
}
