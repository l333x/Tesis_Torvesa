# Cómo instalar las reglas en tus repositorios (15 min, una sola vez)

Va en `teamslash-poc` y `teamslash-api`; en `teamslash-landing`, solo el `CLAUDE.md` y `docs/CAMBIOS.md`.

1. Copia en la raíz de cada repositorio, tal cual: `CLAUDE.md`, la carpeta `.claude/`, `.githooks/`, `.github/` y `docs/CAMBIOS.md`.
   - Si el repositorio ya tiene un `CLAUDE.md` o un `.claude/settings.json`, **no lo pises**: une el contenido y avísale a Victor.
2. En `CLAUDE.md`, reemplaza `RUTA_BOVEDA` por la ruta de la bóveda de la tesis en tu PC.
3. Si en tu PC Python se llama `py` y no `python`, cámbialo en `.claude/settings.json`. Para comprobarlo, escribe `python --version` en la terminal.
4. Activa el gancho de git, que también frena los commits que haces a mano: `git config core.hooksPath .githooks`.
5. En GitHub, en *Settings → Branches → Add rule* para `main`:
   - Require a pull request before merging, con 1 aprobación;
   - Require status checks: «Registro de cambios (kit de la tesis)»;
   - Victor (`l333x`) como colaborador, para que pueda aprobar.
6. Haz la prueba:
   - un commit sin tocar `docs/CAMBIOS.md` tiene que salir **BLOQUEADO**;
   - con la entrada agregada, tiene que pasar.
7. Abre el primer PR con estos archivos. Victor lo aprueba.

**Qué hace cada pieza, en simple:**
- `CLAUDE.md`: Claude Code lo lee solo al abrir el repositorio, así que tu IA arranca sabiendo las reglas.
- `.claude/hooks/inicio.py`: al abrir la sesión, le recuerda las reglas a la IA y le muestra en qué quedaste.
- `.claude/hooks/reglas_git.py`: antes de que la IA haga un commit o un push, revisa que esté el registro y que no vaya a `main`. Si no se cumple, lo bloquea y le dice por qué.
- `.githooks/pre-commit`: hace lo mismo con los commits que haces tú a mano.
- `.github/`: en cada PR, GitHub revisa que el registro y la plantilla estén llenos.

**Probado el 21-dic en un repositorio de prueba:**
- commit sin registro: bloqueado;
- commit con registro: pasa;
- `--no-verify`: bloqueado;
- push a `main`: bloqueado;
- push de una rama: pasa.
