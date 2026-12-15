# Instalar IT Tech y preparar SSH por contraseña

1. En Codex local, conserva la carpeta `it-tech` dentro de `.agents/skills/`. En Work, importa el ZIP como habilidad y abre el chat en «Este equipo» con la carpeta de origen que corresponda.
2. Solo si vas a utilizar SSH por contraseña con PwPush, prepara el entorno una vez. Necesitas Python 3.10+ y acceso autorizado a PyPI. No uses permisos de administrador.
3. Desde la carpeta `it-tech` extraída (la que contiene `SKILL.md`), ejecuta:

   ~~~text
   python scripts/setup-ssh.py
   python scripts/setup-ssh.py --check
   ~~~

   Usa el comando de Python de tu equipo (por ejemplo, `py -3` o `python3`). Para probar sin tocar una instalación existente, añade `--env RUTA_NUEVA` a los dos comandos. El instalador comprueba las versiones y los hashes SHA-256 de las ruedas de PyPI. Mantén `scripts/requirements-ssh.lock` junto al instalador y no desactives la verificación.

4. Cuando un diagnóstico necesite SSH por contraseña, IT Tech comprobará el entorno sin instalarlo por sí sola. Si algo falta, debe avisar antes de abrir un enlace o conectar.

Más detalles: [Preparación de SSH](references/ssh-runtime.md). Ensayado en Windows x64 con Python 3.12. La instalación requiere red para obtener las dependencias.
