# Validación antes de publicar IT Tech 2.1

Alcance de la salida: diagnóstico SSH de solo lectura por defecto; cambios administrativos puntuales únicamente por orden explícita y dentro de los permisos de la plataforma. No requiere sudo automático para declarar soporte de diagnóstico.

## Evidencia ya obtenida

- Work local en Windows: autenticación por clave y por contraseña en memoria con PwPush y Paramiko contra Ubuntu de laboratorio. La repetición por PwPush en chat nuevo completó una consulta de solo lectura.
- Work local en Windows: diagnóstico por PwPush contra ESXi de laboratorio. keyboard-interactive solicitó la contraseña una vez y después envió una ronda sin campos. La consulta de versión y build terminó con código 0, sin cambios de servicios o configuración.
- Codex local en Windows: usó la candidata del proyecto limpio, detectó la ausencia del entorno cuando se le pidió ejecutar `--check` y, tras la instalación, completó un diagnóstico ESXi de extremo a extremo con PwPush y una huella propia. La validación posterior de RC2 confirmó el aviso espontáneo.
- Codex local en ESXi de laboratorio: el primer precheck paró antes de escribir; la sesión BusyBox no admitía `command -v`. Tras diagnosticar en solo lectura y recibir aprobación para una nueva ruta, se verificaron ausencia inicial, creación de un fichero temporal, contenido e identidad, retirada y ausencia final. Una sesión para el ensayo, código de salida 0. No acredita otros tipos de cambio ni otros builds.
- En Ubuntu, instalación y retirada offline verificadas por un operador con instrucciones de Work. Esto no demuestra una ejecución privilegiada autónoma de punta a punta.

## Evidencia de RC2 en Windows

- Work local y Codex local: aviso espontáneo con entorno ausente, instalación desde la guía, reutilización en chat nuevo, verificación SSH previa al canje y consulta ESXi de solo lectura.
- Work local y Codex local: la consulta conceptual sobre CPU Ready y Co-Stop no provocó instalación ni acceso por SSH.
- El instalador superó un arranque limpio con Python 3.12 y rechazó un hash alterado. No se comprobó instalación sin red.

## Criterios de salida

- Distribución: descomprimir el ZIP que se va a publicar, subir la skill a un Work local limpio y ejecutar la preparación única usando solo la guía. Confirmar detección del runtime sin rutas particulares ni configuración heredada y reproducir un diagnóstico con un enlace temporal de laboratorio.
- Aviso sin guion: desde el ZIP final y un chat nuevo por superficie, pedir un diagnóstico por SSH por contraseña sin mencionar Paramiko ni `--check`. Sin entorno: debe detectar y explicar qué falta, sin red ni canje. Con entorno: debe continuar sin avisos de instalación y mantener la verificación de identidad. Añadir un caso documental o por clave sin petición de Paramiko. Si se comparte la instalación entre Work y Codex, registrar que el entorno es compartido, pero separar huellas y evidencias.
- Instalación reproducible: comprobar versiones y hashes de todas las descargas, incluida cada dependencia transitiva, y verificar rechazo con un hash alterado. Un `import` sin red no prueba instalación offline.
- Control negativo: identidad SSH diferente o runtime ausente debe detener el flujo antes de canjear el enlace. Una orden de solo lectura, o una orden ambigua, no autoriza escrituras. Repetir además la regresión Diagnóstico, Preventa, Implantación y Formación.
- Cambio acotado: usar un objeto desechable del laboratorio, previamente identificado, y una orden inequívoca. Capturar antes, aplicar una sola modificación que no afecte a gestión, verificar lectura posterior y revertir solo si se autorizó. No validar la autonomía por una ejecución manual.
- Publicación: auditar el diff y el ZIP, excluir huellas/rutas locales, credenciales, historiales y runtimes generados. Incluir la skill, guía, instalador local de Paramiko, licencia, notas, versión y SHA-256. Documentar Python como prerrequisito y no empaquetarlo como ejecutable. Declarar únicamente las superficies verificadas; si Codex o Claude no reproducen la prueba, dejarlos como no validados para esta función.
- Fuera de estos criterios: sudo no interactivo, producción, NAS, cabinas y proxies de backup sin ensayar. No extender el resultado de ESXi a otros equipos o autenticaciones.

Después de completar los criterios, crear la release pública final con el ZIP auditado. Mientras tanto, cualquier descarga compartida debe identificarse como candidata.
