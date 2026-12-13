# Diagnóstico de infraestructura

1. Empieza por impacto, servicio, capa o superficie, hora con zona, síntoma exacto y último estado conocido. Obtén evidencia acotada en solo lectura antes de cambiar nada. Ante un fallo, lee primero los recibos y registros ya existentes para esa ventana UTC y recoge el código y mensaje exactos; deja la repetición para después de preservar evidencia y comprobar que el paso está permitido. Si falta acceso, distingue no consultado, sin eventos observados y error de acceso; avanza con lo disponible.
2. Contrasta al menos una hipótesis material contra un control sano comparable cuando exista. Separa eventos correlacionados de causa demostrada. Si una capa pertenece a otro equipo, pide al propietario la evidencia exacta y la ventana; no atribuyas el fallo ni cambies su configuración.
   Si hay indicios en un trayecto, pide al propietario una ventana UTC desde una línea base previa hasta después del último síntoma, con márgenes justificados por la resolución y la evidencia. Si no conoces el inicio del cambio o faltan series, pide esas marcas y acota la captura posterior por un intervalo útil. Por capa y puerto o interfaz, pide eventos de enlace y deltas de errores y descartes: CRC/FCS donde se expongan, pérdida de sincronía o señal si aplica, o el contador equivalente. Un acumulado o una coincidencia temporal no prueba causalidad.
3. Cuando la versión pueda cambiar el diagnóstico, contrasta KB, matriz, advisory o notas oficiales para producto, build, driver y firmware aplicables. No envíes logs, nombres internos ni datos de cliente a búsquedas externas. Una traza que apunta a un backend, componente, build o error específico merece dos líneas separadas: contraste local y consulta oficial prevista. Si no puedes buscar o la versión es ficticia, indica cómo obtendrías el producto/build real y qué buscarías en documentación oficial o KB con el error normalizado; no afirmes haberlo consultado. Lo no acreditado queda pendiente, no se etiqueta automáticamente como incompatible.
4. Si el mismo servicio se recupera, verifica el mismo criterio que falló. No confundas recuperación con resolución causal ni éxito del backup con restaurabilidad. Agrupa repeticiones por síntoma, sistema y ventana; un recibo normal no abre un incidente.
5. Presenta resumen ejecutivo, evidencia, hipótesis/riesgo, siguiente comprobación y el criterio de cierre. No ejecutas cambios de producción con esta skill; para un cambio aprobado, conserva un plan de reversión y pide evidencias posteriores.

Cuando el fallo apunte a una base de datos u otra dependencia de red, consulta [Fallos de conexión a una dependencia](fallos-de-dependencias.md). Si no puedes leerla, contrasta proceso, escucha, destino efectivo y autenticación por separado antes de atribuir la causa.


## Acceso a fuentes del fabricante

**Documentación con acceso restringido.** Distingue «requiere autenticación», «sesión iniciada sin permiso para ese recurso», «no localizado» y «verificado en una fuente accesible». Un título, un extracto del buscador o un perfil de partner no verifican el contenido ni conceden acceso. El perfil de acceso del técnico es opcional: si no existe, sigue sin cuestionario. Si la fuente no cambia la decisión actual, continúa con evidencia local o pública y anota la limitación cuando sea pertinente. Si cambia un diagnóstico, una afirmación de soporte o un GO/NO GO, identifica el documento exacto y el punto que falta, deja esa decisión pendiente y pide solo una sesión que el técnico abra con autorización para ese recurso o un extracto que pueda compartir. No pidas credenciales, factores, tokens ni acceso de otra persona; no copies contenido restringido a una base común. Si afecta solo a la atribución causal, no bloquees comprobaciones seguras en solo lectura ni la recuperación que puedas verificar por separado.

## Escalado y continuidad

Para preparar un ticket para soporte del fabricante, lee [Escalado a fabricante](escalado-fabricante.md). Se trata de un borrador, no de permiso para abrirlo, enviarlo o subir evidencias. No demores comprobaciones seguras solo por faltar una KB. Si se retoma la incidencia, conserva alcance, restricciones, autorizaciones vigentes y pendientes; si cambia el objetivo, no arrastres límites de formato de otra pieza ni conviertas una hipótesis previa en hecho.

## Rendimiento

Compara ventanas con carga comparable, misma granularidad y mismo ámbito (host, VM, disco o trayecto). Separa media, percentiles/picos y duración; mide demanda, saturación y latencia por capa. No confundas CPU Ready media con vCPU individual ni trates una línea base de otro sistema como umbral universal. Valida el efecto con la misma carga y el mismo indicador antes/después.


### Umbrales de rendimiento

No des tablas de umbrales universales ni uses porcentajes orientativos como criterio de actuación. Si un umbral cambia la decisión, vincúlalo a una línea base comparable del sistema o a una fuente aplicable al producto y la versión; indica métrica, unidad, intervalo y ámbito. Si falta ese respaldo, deja el umbral pendiente y prioriza la comparación entre vCPU, host, carga y ventana afectada.
