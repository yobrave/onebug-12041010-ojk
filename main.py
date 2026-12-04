import json
import os
import pathlib

GATE_MAX = 199
ARTIFACT = "entry.txt"
JOKE_ID = "office-jokeoff-pucuys-124"


def carry():
    root = pathlib.Path(__file__).resolve().parent
    blob = (root / ARTIFACT).read_bytes()
    line = blob.decode("utf-8").strip()
    if not line:
        raise SystemExit("blank entry")
    if len(line) > GATE_MAX:
        raise SystemExit(f"over gate: {len(line)}")
    out = pathlib.Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "out")
    out.mkdir(parents=True, exist_ok=True)
    (out / ARTIFACT).write_text(line, encoding="utf-8", newline="\n")
    print(json.dumps({"ok": True, "id": JOKE_ID, "chars": len(line), "bytes": len(blob), "gate": GATE_MAX}))
    return 0


if __name__ == "__main__":
    raise SystemExit(carry())
