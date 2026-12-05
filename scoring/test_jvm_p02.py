"""JVM p02-int-bits: each packet declaration is generated and compiled on its own, requests
select it by type, and requests no declaration can express are answered by the adapter
(no real time, sockets or network)."""
import contextlib
import io
import json
from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import patch

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))
sys.path.insert(0, str(ROOT / "jvm"))
import compare_cases
import packet_unit
import trial_jvm

SLOT = "p02-int-bits"
PROBE = [["bits", 9], ["bits", 33], ["bits", 64], ["uint", 32], ["uint", 64]]
TYPES = ["ProbeBits", "BenchBits", "GaugeBits", "EdgeBits"]


def fields(names_shape):
    return [{"name": name, "kind": kind, "width": str(width)} for name, (kind, width) in names_shape]


def request(op, type_name, shape, inp, **extra):
    params = {"schema": {"type": type_name, "fields": fields((f"f{i}", s) for i, s in enumerate(shape))}, **extra}
    return {"v": 1, "slot": SLOT, "op": op, "params": params, "input": inp}


def program(argv):
    text = argv[3].removesuffix("sys.exit(main())\n")
    ns = {}
    with patch.object(sys, "argv", ["runner", *argv[4:]]):
        exec(text, ns)
    return ns


class Layouts(unittest.TestCase):
    def test_published_unit_is_probebits(self):
        self.assertEqual(trial_jvm.packet_layout(trial_jvm._PACKET_UNITS[SLOT]), ("ProbeBits", PROBE))

    def test_alternates_are_distinct_layouts(self):
        shapes = {}
        for path in trial_jvm._PACKET_ALTERNATES[SLOT]:
            name, shape = trial_jvm.packet_layout((ROOT / path).read_text(encoding="utf-8"))
            self.assertEqual(Path(path).stem, name)
            shapes[name] = shape
        self.assertEqual(list(shapes), TYPES[1:])
        self.assertNotIn(PROBE, shapes.values())
        self.assertEqual(len({json.dumps(s) for s in shapes.values()}), 3)
        # Widths under 8, a 63-bit raw field, uint8/uint16, a uint64 first and a byte-aligned total.
        widths = [w for s in shapes.values() for _, w in s]
        self.assertTrue({1, 3, 63} <= set(widths))
        self.assertIn(["uint", 8], shapes["GaugeBits"])
        self.assertEqual(shapes["EdgeBits"][0], ["uint", 64])
        self.assertEqual(sum(w for _, w in shapes["GaugeBits"]) % 8, 0)

    def test_refuses_what_is_not_one_full_range_packet(self):
        bad = ["package trial\ntype A { x bits(0) }\n",
               "package trial\ntype A { x bits(65) }\n",
               "package trial\ntype A { x uint16 | min = 0, max = 65534 }\n",
               "package trial\ntype A { x int16 }\n",
               "package trial\ntype A { x bits(3) }\ntype B { y bits(4) }\n",
               "package trial\ntable A { x uint8 }\n",
               "package other\ntype A { x bits(3) }\n",
               "package trial\ntype A { }\n"]
        for text in bad:
            with self.subTest(text=text), self.assertRaises(ValueError):
                trial_jvm.packet_layout(text)
        self.assertEqual(trial_jvm.packet_layout("// c\npackage trial\ntype A\n{\n  x uint8 | min = 0, max = 255 // c\n}\n"),
                         ("A", [["uint", 8]]))


class Recipe(unittest.TestCase):
    def test_both_languages_build_every_declaration(self):
        for lang in ("kotlin", "scala"):
            with self.subTest(lang=lang):
                build, launch = trial_jvm.recipe(lang, SLOT, ROOT)
                units = json.loads(build[-3])
                self.assertEqual(list(units), TYPES)
                self.assertEqual(units["ProbeBits"], [])
                self.assertEqual(build[-2], trial_jvm._PACKET_UNITS[SLOT])
                for path in trial_jvm._PACKET_ALTERNATES[SLOT]:
                    self.assertEqual(units[Path(path).stem], {"Trial.schema": (ROOT / path).read_text(encoding="utf-8")})
                layouts = json.loads(build[-1])
                self.assertEqual(list(layouts), TYPES)
                self.assertEqual(layouts["ProbeBits"], PROBE)
                self.assertEqual(launch[-1], build[-1])
                self.assertEqual(launch[-2], "")

    def test_each_declaration_generates_its_own_jar(self):
        build, _ = trial_jvm.recipe("kotlin", SLOT, ROOT)
        ns = program(build)
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            generated = {}

            def record(_generator, work, src, artifact, _cp):
                self.assertEqual(sorted(p.name for p in src.iterdir()), ["Trial.schema"])
                generated[artifact.name] = (work.name, (src / "Trial.schema").read_text())

            ns.update(repo=root, assets=root / "assets", tool=lambda _: Path("/bin/true"), run=lambda *a, **k: None,
                      compile_unit=record, scala_libraries=lambda _: "")
            self.assertEqual(ns["main"](), 0)
        self.assertEqual(sorted(generated), ["0.jar", "1.jar", "2.jar", "3.jar"])
        self.assertEqual(len({work for work, _ in generated.values()}), 4)
        self.assertEqual(generated["0.jar"][1], trial_jvm._PACKET_UNITS[SLOT])
        for index, path in enumerate(trial_jvm._PACKET_ALTERNATES[SLOT], 1):
            self.assertEqual(generated[f"{index}.jar"][1], (ROOT / path).read_text(encoding="utf-8"))


class Launch(unittest.TestCase):
    def run_requests(self, requests, lang="scala"):
        _, launch = trial_jvm.recipe(lang, SLOT, ROOT)
        ns = program(launch)
        seen, outputs = [], []
        ns["launch"] = lambda jar, raw: seen.append((jar.name, raw)) or 0
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "request"
            with patch.dict(ns["os"].environ, SPRINT_BENCH_REQUEST=str(path)):
                for body in requests:
                    path.write_bytes(json.dumps(body).encode())
                    out = io.StringIO()
                    with contextlib.redirect_stdout(out):
                        self.assertEqual(ns["main"](), 0)
                    outputs.append(out.getvalue())
        return seen, outputs

    def test_each_type_selects_its_artifact_and_the_request_is_unchanged(self):
        layouts = json.loads(trial_jvm.recipe("scala", SLOT, ROOT)[1][-1])
        bodies = [request("decode", name, layouts[name], {"bytes": "00"}) for name in TYPES]
        # Every value text reaches the candidate, whatever it is.
        bodies.append(request("encode", "ProbeBits", PROBE,
                              {"f0": "007", "f1": "", "f2": "-1", "f3": "12a", "f4": "18446744073709551616"}))
        seen, outputs = self.run_requests(bodies)
        self.assertEqual([jar for jar, _ in seen], ["0.jar", "1.jar", "2.jar", "3.jar", "0.jar"])
        for (_, raw), body in zip(seen, bodies):
            self.assertEqual(json.loads(raw), body)
        self.assertEqual(outputs, [""] * len(bodies))

    def test_inexpressible_requests_are_answered_range_by_the_adapter(self):
        bodies = [request("decode", "ZeroWidth", [["bits", 7], ["bits", 0]], {"bytes": "05"}),
                  request("encode", "WideWidth", [["bits", 5], ["bits", 65]], {"f0": "1", "f1": "0"}),
                  request("encode", "ProbeBits", PROBE, {"values": ["1", "2"]}, value_list=True)]
        for lang in ("kotlin", "scala"):
            seen, outputs = self.run_requests(bodies, lang)
            self.assertEqual(seen, [])
            self.assertEqual([json.loads(o) for o in outputs], [{"ok": False, "reason": "range"}] * 3)
            self.assertTrue(all(o.endswith("\n") and o.count("\n") == 1 for o in outputs))

    def test_a_layout_without_a_declaration_is_an_infrastructure_error(self):
        bad = [request("decode", "ProbeBits", [["bits", 9]], {"bytes": "00"}),
               request("decode", "BenchBits", PROBE, {"bytes": "00"}),
               request("decode", "Unknown", PROBE, {"bytes": "00"}),
               request("decode", "ProbeBits", PROBE, {"bytes": "00"}, value_list=False),
               request("decode", "ProbeBits", PROBE, {"bytes": "00"}, unit="x")]
        bad[0]["params"]["schema"]["fields"][0]["width"] = 9
        for body in bad:
            with self.subTest(body=body), self.assertRaises((ValueError, TypeError, KeyError)):
                self.run_requests([body])


class PacketUnitSplit(unittest.TestCase):
    """The referee's judge route (jvm/packet_unit.py) splits the same way as the launch."""

    def test_rows_split_by_declaration_and_inexpressible_rows_are_answered(self):
        layouts = json.loads(trial_jvm.recipe("kotlin", SLOT, ROOT)[1][-1])
        rows = [request("decode", "EdgeBits", layouts["EdgeBits"], {"bytes": "00"}),
                request("decode", "ProbeBits", PROBE, {"bytes": "00"}),
                request("decode", "ZeroWidth", [["bits", 7], ["bits", 0]], {"bytes": "05"}),
                request("encode", "EdgeBits", layouts["EdgeBits"], {"values": ["1"]}, value_list=True),
                request("encode", "EdgeBits", layouts["EdgeBits"], {"f0": "1", "f1": "2"})]
        ledger = [(json.dumps(r).encode(), {"ok": False, "reason": "range"}) for r in rows]
        units, answered = packet_unit.p02_split(ledger, ROOT)
        self.assertEqual([trial_jvm.packet_layout(text)[0] for text, _ in units], ["ProbeBits", "EdgeBits"])
        self.assertEqual([len(group) for _, group in units], [1, 2])
        self.assertEqual([json.loads(raw)["params"]["schema"]["type"] for raw, _ in answered], ["ZeroWidth", "EdgeBits"])
        self.assertEqual(packet_unit.RANGE, {"ok": False, "reason": "range"})
        bad = [(json.dumps(request("decode", "EdgeBits", PROBE, {"bytes": "00"})).encode(), {})]
        with self.assertRaises(compare_cases.InfrastructureError):
            packet_unit.p02_split(bad, ROOT)


if __name__ == "__main__":
    unittest.main()
