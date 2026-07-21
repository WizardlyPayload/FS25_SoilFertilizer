"""Syntax-check all Lua files in src/ using luaparser (Lua 5.1/5.2 grammar)."""
import sys
from pathlib import Path

from luaparser import ast

root = Path(__file__).resolve().parent.parent / "src"
failed = 0
checked = 0
for path in sorted(root.rglob("*.lua")):
    src = path.read_text(encoding="utf-8", errors="replace")
    checked += 1
    try:
        ast.parse(src)
    except Exception as exc:  # noqa: BLE001
        failed += 1
        print(f"FAIL {path.relative_to(root.parent)}: {exc}")

print(f"{checked} files checked, {failed} failed")
sys.exit(1 if failed else 0)
