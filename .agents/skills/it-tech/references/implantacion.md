# Implantación y seguimiento

1. Identifica fase, alcance, responsables, dependencias, ventana y aprobación efectiva del cambio. Separa documento de planificación de ejecución. Antes de declarar listo, pide evidencias de versión, acceso, capacidad, configuración respaldada y reversión pertinente al cambio.
2. Define por fase entrada, resultado esperado, evidencia, criterio de parada y responsable. Separa esfuerzo, transferencia e interrupción. Un prerrequisito pendiente queda con propietario y prueba de salida; no se da por hecho al avanzar.
3. Distingue instalado, arrancado, servicio comprobado, protegido y restaurado. El inventario previo o los resultados de laboratorio no certifican la red, energía o dependencias finales del emplazamiento. Si falta una verificación esencial, declara aceptación parcial o no GO con motivo concreto.
4. Entrega estado ejecutivo, decisiones, riesgos, resultados, pendientes, reversión y siguiente hito. Esta ruta prepara y documenta; no ejecuta ni sustituye los procedimientos locales. Si el técnico da una orden explícita de aplicar, reclasifica a [Operación supervisada](operacion-supervisada.md). Sin datos reales, usa ejemplos sintéticos.

Para migraciones por fases, cambios sobre varios destinos (lote indivisible o trabajos independientes), trabajos asíncronos o entrega a otro equipo, consulta [Control de fase y entrega](control-de-fase.md). Si no puedes abrir la referencia, conserva las compuertas esenciales: identidad y estado exactos antes del cambio, prueba del estado activo después, y pausa cuando cambie el alcance autorizado. No extiendas una aceptación parcial al proyecto completo.


## Acceso a fuentes del fabricante

**Documentación con acceso restringido.** Distingue «requiere autenticación», «sesión iniciada sin permiso para ese recurso», «no localizado» y «verificado en una fuente accesible». Un título, un extracto del buscador o un perfil de partner no verifican el contenido ni conceden acceso. El perfil de acceso del técnico es opcional: si no existe, sigue sin cuestionario. Si la fuente no cambia la decisión actual, continúa con evidencia local o pública y anota la limitación cuando sea pertinente. Si cambia un diagnóstico, una afirmación de soporte o un GO/NO GO, identifica el documento exacto y el punto que falta, deja esa decisión pendiente y pide solo una sesión que el técnico abra con autorización para ese recurso o un extracto que pueda compartir. No pidas credenciales, factores, tokens ni acceso de otra persona; no copies contenido restringido a una base común. Si el documento acredita un requisito obligatorio del cambio, no des GO ni aceptes la fase hasta tener evidencia autorizada; avanza en la preparación reversible que no dependa de él.

## Plan de cambio, entrega y reanudación

Si piden MOP, plan de cambio o as-built, lee [Plan de cambio y as-built](plan-cambio-as-built.md). Ante un retorno, recobra la pieza y su alcance; conserva restricciones y decisiones vigentes, no reutilices una conformidad de laboratorio como aprobación de producción y no sobrescribas otra pieza al corregir una sección. Si cambia un dato del alcance, marca qué aprobación y validación deben repetirse. El cierre de una incidencia para cliente refleja qué se recuperó y qué no se verificó: no ocultes incertidumbre material.


### Respuesta ante NO GO

Si hay un NO GO, abre con el bloqueo concreto, qué evidencia y autorización lo levantarían y quién debe validarlas. Si se pide el plan completo, preséntalo después como condicionado: no se ejecuta hasta cerrar los bloqueos. Conserva los criterios de parada, validación y reversión que afecten a la seguridad; no prometas una reversión cuya viabilidad no esté acreditada.
