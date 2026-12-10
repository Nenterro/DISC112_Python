"""Export a video's narration (its N dict) to scripts/<module>.md.

Usage:  .venv/Scripts/python -m engine.export_script videos/u1_01_first_program.py "Unit 1 · Video 1.1: Your first program" "Prepares for Lab 8."
Chapter headings come from output/<Scene>/chapters.txt when it exists.
"""
import ast
import sys
from pathlib import Path


def main(path, title, blurb=""):
    path = Path(path)
    tree = ast.parse(path.read_text(encoding="utf-8"))
    narr = None
    for node in tree.body:
        if isinstance(node, ast.Assign) and getattr(node.targets[0], "id", None) == "N":
            narr = {kw.arg: ast.literal_eval(kw.value) for kw in node.value.keywords}
    out = [f"# Script — {title}", ""]
    if blurb:
        out += [blurb, ""]
    out += ["Each [tag] is one narration beat in the video.", ""]
    for k, v in narr.items():
        out += [f"[{k}] {v}", ""]
    dest = path.parent.parent / "scripts" / (path.stem + ".md")
    dest.write_text("\n".join(out), encoding="utf-8")
    print(dest, len(narr), "beats,", sum(len(v.split()) for v in narr.values()), "words")


if __name__ == "__main__":
    main(*sys.argv[1:])
