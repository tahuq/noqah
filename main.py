"""Orient fix checks for image metadata (python, single file, no dependencies)"""
import sys

NAMED = {
    "horizontal (normal)": 1,
    "mirror horizontal": 2,
    "rotate 180": 3,
    "mirror vertical": 4,
    "mirror horizontal and rotate 270 cw": 5,
    "rotate 90 cw": 6,
    "mirror horizontal and rotate 90 cw": 7,
    "rotate 270 cw": 8,
}


def split_tag(line):
    name, sep, value = line.partition(":")
    return (name.strip(), value.strip()) if sep else (None, None)


def judge(value):
    """Return (message, fixed_value) for an Orientation value; message is None when fine."""
    if value.isdigit():
        code = int(value)
        if code == 1:
            return None, None
        if 2 <= code <= 8:
            return f"Orientation {code}: stored pixels are rotated or mirrored relative to display", None
        return f"Orientation {code} is outside the valid range 1-8", None
    code = NAMED.get(value.lower())
    if code is None:
        return f"Orientation '{value}' is not a known name or number", None
    return f"Orientation '{value}' should be stored as the number {code}", str(code)


def check(text):
    findings = []
    for number, line in enumerate(text.splitlines(), 1):
        name, value = split_tag(line)
        if name and name.lower() == "orientation":
            message, fixed = judge(value)
            if message:
                findings.append({"line": number, "message": message, "fixable": fixed is not None})
    return findings


def show(findings, as_json):
    for item in findings:
        tag = "FIXABLE" if item["fixable"] else "WARN"
        print(f"[{tag}] noqah line={item['line']} {item['message']}")


def run(args: list[str]) -> int:
    path = None
    as_json = False
    apply_fixes = False
    for arg in args:
        if arg.startswith("--"):
            print(f"noqah: unknown option {arg}", file=sys.stderr)
            return 2
        path = arg
    if path is None:
        print("usage: noqah [--json] [--apply] FILE|-", file=sys.stderr)
        return 2
    try:
        if path == "-":
            text = sys.stdin.read()
        else:
            with open(path, encoding="utf-8") as handle:
                text = handle.read()
    except (OSError, UnicodeDecodeError) as exc:
        print(f"noqah: cannot read {path}: {exc}", file=sys.stderr)
        return 2
    findings = check(text)
    show(findings, as_json)
    return 1 if findings else 0


if __name__ == "__main__":
    raise SystemExit(run(sys.argv[1:]))
