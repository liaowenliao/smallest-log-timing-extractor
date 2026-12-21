import os
import subprocess
import sys
import tempfile

ROOT = os.path.dirname(os.path.abspath(__file__))


def run_case(content, filename="case.in"):
    src = open(os.path.join(ROOT, "main.py"), encoding="utf-8").read()
    with tempfile.TemporaryDirectory() as tmp:
        inp = os.path.join(tmp, "input")
        out = os.path.join(tmp, "output")
        os.makedirs(inp)
        os.makedirs(out)
        with open(os.path.join(inp, filename), "w", encoding="utf-8") as fh:
            fh.write(content)
        script = os.path.join(tmp, "main_rewritten.py")
        with open(script, "w", encoding="utf-8") as fh:
            fh.write(src.replace("/input", inp).replace("/output", out))
        subprocess.run([sys.executable, script], check=True)
        out_file = os.path.join(out, filename[:-2] + "out")
        with open(out_file, "rb") as fh:
            return fh.read().decode("utf-8")


cases = [
    ("single line", "INFO took=12ms done\n", "12"),
    (
        "multi line mixed",
        "took=5ms\nno timing here\nWARN took=100ms\ntook=7ms\n",
        "112",
    ),
    ("no took lines", "hello\nworld\ntook=ms\n", "0"),
    ("two took on one line", "a took=3ms b took=40ms c\n", "43"),
    ("empty file", "", "0"),
]

lines = []
expected = 0
for i in range(5000):
    n = i % 250
    lines.append(f"line {i} took={n}ms")
    expected += n
cases.append(("5000 lines", "\n".join(lines) + "\n", str(expected)))

for name, content, want in cases:
    got = run_case(content)
    assert got == want, f"{name}: got {got!r}, want {want!r}"
    print(f"PASS {name}: {got}")

print(f"ALL {len(cases)} CASES PASSED")
