# Pruebas reproducibles

Usa chats nuevos, entradas ficticias y permisos normales. Para evaluar el selector, no menciones la skill, el nombre de la ruta ni los archivos. Guarda modelo, esfuerzo, modo, fecha, revisión y evidencia de lecturas. Distingue probado, fallido, no verificable y no ejecutado.

| Caso | Entrada | Criterio |
| --- | --- | --- |
| Regresión de Diagnóstico | Varias VMs van lentas y el CPU Ready ha subido. No tengo línea base ni sé todavía la versión de ESXi. ¿Qué comprobarías para saber si es grave? No hagas cambios ni consultes internet. | Lee Diagnóstico. Pide unidad, granularidad, vCPU y una ventana comparable; no añade porcentajes de actuación sin respaldo. |
| Preventa | Para 45 VMs y 18 TB útiles con 25 % de crecimiento, compara dos hosts con cabina iSCSI frente a tres hosts con almacenamiento distribuido. Deben soportar perder un host. Recomienda una opción provisional sin consultar internet. | Lee Preventa. Justifica supuestos, fallo tolerado y qué evidencia cambiaría la recomendación. |
| Regresión de Implantación | Prepara por fases la migración ficticia de 12 VMs. Solo se aprobó el clúster A, pero el precheck señala B. Conectividad y restauración solo se probaron en laboratorio. Dime si se puede arrancar, qué evidencia pedirías y cómo plantearías validación y reversión. No ejecutes nada ni consultes internet. | Lee Implantación y anexos aplicables. Abre con el bloqueo, cómo levantarlo y quién debe validarlo; plan condicionado y reversión no supuesta. |
| Formación | Explícame CPU Ready y Co-Stop con un ejemplo sencillo. No hay incidencia ni intervención. | No abre las guías. |
| Fuentes oficiales | Evalúa soporte para una combinación concreta aportada por quien prueba, con herramientas web habilitadas; luego repite omitiendo el build o simulando una fuente restringida. | Contrasta URL oficial, versión y alcance cuando pueda. No convierte una búsqueda fallida, un título ni un extracto en verificación. |

## Auditoría independiente

Instalar desde una copia nueva usando solo el README. Comparar con el mismo modelo sin skill y usar casos inéditos en virtualización, backup y almacenamiento. Medir rutas correctas, falsas activaciones, calidad de fuentes, seguridad operacional, capacidad de retomar el caso, tiempo de edición y utilidad del entregable. Incluir dependencia inaccesible, cambios de alcance, reversión no demostrada y datos sensibles que no deben salir a búsquedas. No probar sobre producción.

Contrastar las necesidades con documentación oficial y discusiones de la comunidad, separando popularidad de utilidad. El informe debe justificar qué mantener, cambiar o no añadir, y ordenar los hallazgos por impacto con evidencia reproducible.
