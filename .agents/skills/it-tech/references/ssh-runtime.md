# Preparación única de SSH por contraseña

Esta preparación se incluye con la skill. Solo instala una biblioteca local: no abre sesiones SSH, no procesa secretos y no cambia permisos. Hace falta si vas a usar el método de contraseña con PwPush y no tienes otro cliente en memoria aprobado. **Importar la skill no ejecuta el instalador**.

## Instalar

Con Python 3.10+ y acceso autorizado a PyPI, ejecuta desde la raíz de la copia local:

~~~text
python .agents/skills/it-tech/scripts/setup-ssh.py
~~~

Usa el comando con que se inicia Python en tu equipo (por ejemplo, python3 o py -3). Si solo tienes el paquete de la skill, ejecuta su archivo scripts/setup-ssh.py con el mismo intérprete. No uses permisos de administrador. El instalador comprueba o crea un entorno dedicado en ~/.it-tech/ssh-venv y muestra la ruta del intérprete que debe usar Work o Codex. Las dependencias se descargan como ruedas binarias desde PyPI con versiones y hashes SHA-256 fijados, incluidos los paquetes transitivos. Mantén `requirements-ssh.lock` junto al instalador. Si la comprobación de integridad falla o no hay una rueda compatible, detente; no desactives la verificación. Si quieres una prueba aislada sin tocar una instalación existente, añade `--env RUTA_NUEVA` tanto al comando de instalación como a `--check`. Si tu organización exige un catálogo interno o el entorno no admite terminal local, sigue su procedimiento o usa una integración aprobada; no cambies el sandbox ni la verificación TLS.

## Comprobación automática en el primer uso

Cuando el técnico pida usar el entorno incluido para SSH por contraseña, incluso si ya adjuntó un enlace de PwPush, invoca `scripts/setup-ssh.py --check` con Python 3.10+ antes de abrir el enlace o iniciar conexiones. No esperes a que te pidan la comprobación. `--check` comprueba que las versiones instaladas coincidan con todas las entradas aplicables de `requirements-ssh.lock`, que Paramiko se pueda importar y que no haya dependencias incompatibles. No instala ni usa la red. Los hashes se comprueban al descargar las ruedas en una instalación nueva; no se vuelven a verificar los archivos instalados. Si reutilizas un entorno desviado, el instalador no lo modifica ni lo declara listo: usa `--env RUTA_NUEVA` para preparar otro. Si no hay Python compatible, el entorno falta o está incompleto, o no dispones de terminal local, indica qué falta o no pudiste verificar y cómo continuar. No pidas ni abras PwPush hasta superar la comprobación. No instales nada sin autorización. La importación de la skill no activa una comprobación en segundo plano.

Si la comprobación pasa, no hace falta anunciar la preparación: usa el intérprete que devuelve (`~/.it-tech/ssh-venv/Scripts/python.exe` en Windows, `~/.it-tech/ssh-venv/bin/python` en otros sistemas; si hay una ruta distinta aprobada, compruébala con `--env`). El entorno es reutilizable, pero su comprobación no concede permisos ni garantiza conectividad. Para un acceso autorizado por clave u otro método que no use este entorno, no pidas instalarlo.

Para un primer ensayo usa un chat nuevo, un servidor de laboratorio, un enlace nuevo de una vista y una operación de solo lectura (p. ej., hostname). Comprueba la huella antes del canje, autentica solo con la contraseña, cierra la sesión y registra el resultado sin contenido sensible. La elevación de privilegios es una autorización independiente. PwPush es una opción aprobable para equipos sin clave, no un requisito para conexiones que ya tienen otro método autorizado.

## Servidores que anuncian keyboard-interactive

Elige antes del canje el método SSH autorizado y compatible con el destino. Un rechazo de password o BadAuthenticationType no demuestra que la contraseña sea incorrecta. Si el host usa keyboard-interactive (observado en el ESXi de laboratorio), Paramiko puede usar auth_interactive de forma explícita. Valida primero la huella de esa misma conexión. Responde a rondas de cero campos con una lista vacía. Entrega la contraseña solo una vez, ante una sola petición inequívoca sin eco; no contestes a peticiones repetidas, ambiguas, con eco, de varios campos, de OTP o de otro factor. No cambies de método ni reintentes sin nueva autorización. Usa un tiempo límite y registra solo el resultado, el método y, si ayuda, el número de campos por ronda y la acción tomada, nunca el secreto o el contenido del desafío.

El ensayo de solo lectura ejecuta únicamente vmware -vl para verificar versión/build y cierra la sesión. No habilita servicios ni concede permisos para cambios. Consulta [RFC 4256](https://www.rfc-editor.org/rfc/rfc4256#section-3.3) para el tratamiento de rondas sin campos.
