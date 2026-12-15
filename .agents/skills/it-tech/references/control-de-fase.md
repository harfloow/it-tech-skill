# Control de fase y entrega

## Compuertas antes de actuar
- Distingue quien planifica, quien autoriza, quien ejecuta y quien acepta. La aprobación cubre entorno, equipo, acción, ventana y exclusiones; si cambia uno, no heredes el permiso.
- El plan exige que el operador, antes de la primera escritura, verifique identidad inequívoca del equipo y su estado observado frente a la base aprobada. Identidad ambigua, cambios ajenos, baseline inesperada o precheck fallido: para. Si el encargo autorizó un lote con condición de parar todo, no sigas sobre los equipos sanos por tu cuenta.
- Espera evidencia de finalización entre pasos dependientes. Que la herramienta acepte una orden, que un controlador muestre el trabajo completado o que un monitor deje de emitir no prueban que el estado objetivo esté activo. Comprueba el estado efectivo con una lectura posterior e identifica lo no observado.
- Control de fase no autoriza escrituras. Para una acción permitida y ordenada explícitamente, aplica también [Operación supervisada](operacion-supervisada.md). El resto queda para el operador bajo el procedimiento aplicable. Una reversión no verificada se anota como riesgo; si una acción es irreversible no inventes una salida.

## Matriz de aceptación
Para cada fase: requisito, estado, prueba y criterio, alcance y momento de la observación, responsable, pendiente y condición de parada/reanudación. Usa estados como no iniciado, bloqueado, parcial y aceptado; evita extender el PASS local al proyecto entero.

Separa: preproducción, sede final, servicio validado, protección y recuperación. Si la red, energía o DNS son temporales, registra dependencias, responsable de la sustitución, configuración previa a conservar y comprobación desde el entorno final. No presupongas que un éxito en laboratorio se mantendrá con la topología definitiva.

Distingue backup de configuración, ejecución de backup y restauración probada y funcional. Cuando recuperación condicione el GO o la aceptación, contrasta por servicio y escenario el RPO con el último punto consistente realmente recuperable y el RTO con el tiempo medido hasta la validación funcional, incluidas dependencias. Registra objetivos, marcas de tiempo y evidencia; el arranque por sí solo no demuestra recuperación. Si falta evidencia de recuperación para un cambio dependiente, bloquea el GO de ese cambio sin detener actividades independientes que sigan autorizadas.

## Traspaso
Entrega un registro autocontenido en Markdown o texto simple cuando el receptor no pueda abrir el archivo original: fase, cambios hechos y no hechos, evidencia de cada estado, riesgos aceptados y por quién, pendientes con responsable, próxima comprobación y condición de no ejecutar. Excluye secretos y vincula evidencias solo en sus ubicaciones autorizadas.