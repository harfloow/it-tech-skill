# Cambios

## 2.1.1

- El instalador compara las versiones instaladas con todas las entradas aplicables del lock. Mantiene la comprobación de importación de Paramiko y de compatibilidad de pip.
- Un entorno incompleto o divergente no se declara listo ni se modifica automáticamente; la instalación limpia conserva la verificación de hashes de las descargas.
- Instalación limpia y regresión de la comprobación verificadas en Windows y Linux, sin abrir conexiones SSH.

## 2.1.0

- La instalación de SSH comprueba los hashes de Paramiko y de sus dependencias transitivas.
- IT Tech comprueba el entorno al primer uso que lo necesite y avisa si falta.
- Añadida validación previa de shells reducidas, a partir de un ensayo reversible en ESXi.

## 2.1.0-rc.1

- Nueva ruta optativa de operación supervisada desde el chat, sin ejecutor adicional.
- Solo lectura por defecto; no cambia las políticas de los proyectos ni concede permisos.
- Añadidas pruebas reproducibles para solicitud explícita, alcance ambiguo, acceso y verificación. La validación de esa candidata se completó antes de publicar 2.1.0.

- Documentada la autenticación SSH por contraseña en memoria como opción autorizada; Paramiko no es una dependencia obligatoria.

- Incluida una preparación local reutilizable para el acceso por contraseña. La skill comprueba el entorno sin red antes de conectar o canjear enlaces y avisa si falta algo, sin instalarlo por sí sola.

- Añadidas comprobaciones de compatibilidad de la shell remota antes de escribir, con un caso de ESXi BusyBox y verificación de reversión en laboratorio.

## 2.0.1

- Aclarada la instalación de Work local y separadas las instrucciones opcionales de Work en la nube.
- Sin cambios en la skill, sus referencias ni el flujo de Claude.

## 2.0.0

Primera versión estable como copiloto de solo lectura. Validada con casos ficticios en Codex y Work en Windows; no incluye un ejecutor ni acredita pruebas en infraestructura.

- Límite uniforme de solo lectura y autorización reservada al operador.
- Compatibilidad sin incidencia en Preventa; diferenciados soporte condicionado, vigencia y recomendación.
- Evidencia de recuperación por servicio y nuevas regresiones reproducibles.

## 2.0.0 (primera candidata)

- Rutas de diagnóstico, preventa e implantación con selector por entregable y control negativo de formación.
- Diagnóstico: no convertir porcentajes orientativos en umbrales de actuación sin respaldo aplicable.
- Implantación: abrir un NO GO con bloqueo, evidencia y responsable; mantener el plan condicionado y la reversión verificable.
- Documentadas la instalación local, la configuración de Work y la prueba en una instalación limpia.
