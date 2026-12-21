"""Al abrir Claude Code: recuerda las reglas del kit y muestra la última entrada de docs/CAMBIOS.md.

Lo que imprime este programa entra como contexto de la sesión.
"""
import pathlib
import sys

sys.stdout.reconfigure(encoding="utf-8")
raiz = pathlib.Path(__file__).resolve().parents[2]
cambios = raiz / "docs" / "CAMBIOS.md"

print("REGLAS DEL KIT DE LA TESIS (obligatorias): lee CLAUDE.md y 00_LEEME_PRIMERO.md del kit antes de escribir código.")
print("Solo la lista cerrada (§5). Plan primero. Si cambia un flujo, un rol o una pantalla: pregunta a Victor.")
print("Commit solo con docs/CAMBIOS.md actualizado; nada directo a main; nunca --no-verify.")
if cambios.exists():
    texto = cambios.read_text(encoding="utf-8")
    partes = texto.split("\n## ")
    if len(partes) > 1:
        print("\nÚLTIMA ENTRADA DE docs/CAMBIOS.md:\n## " + partes[-1][:1500])
else:
    print("\nFALTA docs/CAMBIOS.md: créalo con la plantilla del kit antes de cualquier cambio.")
