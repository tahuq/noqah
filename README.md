# noqah

noqah exists because orient fix on image metadata kept going wrong in our scripts.

Orient fix checks for image metadata (python, single file, no dependencies)

## Documentation

- [Usage](./USAGE.md)
- [Design](./DESIGN.md)

## Setup

```sh
pip install git+https://github.com/tahuq/noqah
```

Zero dependencies; requires Python 3.10 or newer.

## Quick start

```sh
python -m noqah sample.exif
```

From code:

```python
from main import run

code = run(["--apply", "sample.exif"])
raise SystemExit(code)
```

Returns 0 if nothing was found, 1 if any check failed, 2 if the input could not be read.

## Command-line options

| Option | Effect |
|---|---|
| `--from-stdin` | take input on standard input |
| `--first N` | check only the first N tags |
| `--json` | emit a JSON array of findings |
| `--stop` | halt after the first failing check |

## The problem

What goes wrong in practice: XMP and IPTC can hold conflicting values for the same field; and separately, metadata can leak location and device details when images are shared.

## Checks

- Resizing tools often drop metadata silently.
- GPS coordinates in EXIF are rationals in degrees, minutes and seconds.
- EXIF date-times have no time zone unless the offset tags are present.
- EXIF orientation means stored pixels may be rotated relative to display.

## Common questions

**Same input, same output?**
Yes, byte for byte.

**Large inputs?**
It reads tags incrementally, so memory use stays low.


## Reporting issues

Please paste the exact input; most bugs are edge cases.

## Reference

XMP and IPTC can hold conflicting values for the same field. Metadata can leak location and device details when images are shared. Resizing tools often drop metadata silently. GPS coordinates in EXIF are rationals in degrees, minutes and seconds. EXIF date-times have no time zone unless the offset tags are present. EXIF orientation means stored pixels may be rotated relative to display.

## Example run

```
[OK] noqah tag=1 XMP and IPTC can hold conflicting values for the same field
[WARN] noqah tag=2 metadata can leak location and device details when images ar
[FIXABLE] noqah tag=3 resizing tools often drop metadata silently
[WARN] noqah tag=4 GPS coordinates in EXIF are rationals in degrees, minutes an
[WARN] noqah tag=5 EXIF date-times have no time zone unless the offset tags are
[OK] noqah tag=6 EXIF orientation means stored pixels may be rotated relative
[FIXABLE] noqah tag=7 XMP and IPTC can hold conflicting values for the same field
[OK] noqah tag=8 metadata can leak location and device details when images ar
[FIXABLE] noqah tag=9 resizing tools often drop metadata silently
```

## How it is tested

Tests run every check against small inputs and compare the result with a golden file. Regressions get a new golden file.

## Principles

Everything is a command-line option. Fails closed; options open it up. Results on stdout, errors on stderr.

## Releases

- No release yet.
