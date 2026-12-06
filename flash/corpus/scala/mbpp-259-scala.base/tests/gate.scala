// canary: sprint-corpus-8e590763-51cf-4b4f-944c-31b67ef430cf
import java.io.{ByteArrayInputStream, DataInputStream}
import java.nio.charset.StandardCharsets.UTF_8
import java.util.Base64
import scala.reflect.ClassTag
import scala.util.Using
import scala.util.control.NonFatal

object FunctionDriver {
  def readString(in: DataInputStream): String = {
    val bytes = new Array[Byte](in.readInt())
    in.readFully(bytes)
    new String(bytes, UTF_8)
  }

  def quote(s: String): String = {
    val out = new StringBuilder("\"")
    s.foreach {
      case '"'  => out.append("\\\"")
      case '\\' => out.append("\\\\")
      case c if c < ' ' || c > '~' => out.append(f"\\u${c.toInt}%04x")
      case c => out.append(c)
    }
    out.append('"').toString
  }

  def number(v: Double): String = {
    if (!java.lang.Double.isFinite(v)) throw new IllegalStateException("non-finite result")
    java.lang.Double.toString(v)
  }

  type Encoder = PartialFunction[Any, String]
  val longJson: Encoder = { case n: Long => n.toString }
  val doubleJson: Encoder = { case n: Double => number(n) }
  val booleanJson: Encoder = { case b: Boolean => b.toString }
  val stringJson: Encoder = { case s: String => quote(s) }

  def listJson(item: Encoder): Encoder = {
    case xs: List[?] => xs.iterator.map(item).mkString("[", ",", "]")
  }
  def setJson(item: Encoder): Encoder = {
    case xs: Set[?] => xs.iterator.map(item).mkString("[", ",", "]")
  }
  def mapJson(item: Encoder): Encoder = {
    case xs: Map[?, ?] =>
      xs.iterator.map { case (key, value) => stringJson(key) + ":" + item(value) }.mkString("{", ",", "}")
  }
  def optionalJson(item: Encoder): Encoder = {
    case None => "null"
    case Some(value) => item(value)
  }
  def tupleJson[T <: Product: ClassTag](fields: Encoder*): Encoder = {
    case row: T if row.productArity == fields.size =>
      fields.iterator.zip(row.productIterator).map { case (field, value) => field(value) }.mkString("[", ",", "]")
  }

  def call(fn: String, in: DataInputStream): String = fn match {
    case "maximize_elements" =>
      val result = Solution.`maximize_elements`(Iterator.fill(in.readInt())(Tuple2(in.readLong(), in.readLong())).toList, Iterator.fill(in.readInt())(Tuple2(in.readLong(), in.readLong())).toList)
      "{\"v\":" + listJson(tupleJson[Tuple2[?, ?]](longJson, longJson)).apply(result) + "}"
    case _ => throw new IllegalStateException("unknown function")
  }

  def main(args: Array[String]): Unit = {
    val results = System.out
    System.setOut(System.err)
    Console.withOut(System.err) {
      Using.resource(scala.io.Source.fromFile(args(0), "UTF-8")) { source =>
        for (line <- source.getLines().drop(1)) {
          val parts = line.split("\t", -1)
          val in = new DataInputStream(new ByteArrayInputStream(Base64.getDecoder.decode(parts(2))))
          val output = try call(parts(1), in)
                       catch { case NonFatal(e) => "{\"x\":" + quote(e.getClass.getName) + "}" }
          results.println("@@case " + parts(0) + " " + output)
        }
      }
    }
  }
}
