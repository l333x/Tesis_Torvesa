"""Gancho de Claude Code: bloquea los commits y pushes que se saltan las reglas del kit.

Lee el comando que la IA va a ejecutar. Si es un git commit sin docs/CAMBIOS.md en el área de preparación,
un push a main o un --no-verify, lo bloquea (código de salida 2) y le explica a la IA por qué.
"""
import json
import re
import subprocess
import sys

sys.stdout.reconfigure(encoding="utf-8")
sys.stderr.reconfigure(encoding="utf-8")

try:
    datos = json.load(sys.stdin)
except Exception:
    sys.exit(0)

comando = (datos.get("tool_input") or {}).get("command", "") or ""


def bloquear(motivo: str) -> None:
    print(f"BLOQUEADO por las reglas del kit de la tesis: {motivo}", file=sys.stderr)
    sys.exit(2)


if "--no-verify" in comando or re.search(r"\bcommit\b.*\s-n\b", comando):
    bloquear("no se permite saltarse los ganchos (--no-verify).")

if re.search(r"\bgit\b.*\bcommit\b", comando):
    preparados = subprocess.run(
        ["git", "diff", "--cached", "--name-only"], capture_output=True, text=True
    ).stdout.split()
    agrega_todo = re.search(r"\bcommit\b.*\s-(a|am|-all)\b", comando)
    if "docs/CAMBIOS.md" not in preparados and not (
        agrega_todo
        and "docs/CAMBIOS.md"
        in subprocess.run(["git", "diff", "--name-only"], capture_output=True, text=True).stdout.split()
    ):
        bloquear(
            "el commit no incluye docs/CAMBIOS.md. Agrega la entrada (fecha, qué cambió, flujo y RQ, "
            "cómo se probó, horas, si toca la tesis) y haz `git add docs/CAMBIOS.md`."
        )

if re.search(r"\bgit\b.*\bpush\b", comando):
    rama = subprocess.run(
        ["git", "rev-parse", "--abbrev-ref", "HEAD"], capture_output=True, text=True
    ).stdout.strip()
    if rama in ("main", "master") or re.search(r"\b(main|master)\b", comando.split("push", 1)[1]):
        bloquear("nada va directo a main. Crea una rama, súbela y abre un PR con la plantilla; Victor lo aprueba.")

sys.exit(0)
