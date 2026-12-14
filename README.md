# IT Tech 2.0.1

Skill en español para ingenieros de virtualización, backup y almacenamiento. Organiza el diagnóstico, la preventa y la implantación a partir del entregable que pide el técnico. La skill actúa en solo lectura: no cambia infraestructura ni concede permisos para operarla. Esta versión no incluye un ejecutor, conexiones a dispositivos ni permisos de escritura.

| Ruta | Cuándo usarla |
| --- | --- |
| Diagnóstico | Investigar síntomas, contrastar evidencia o redactar un escalado. |
| Preventa | Comparar, dimensionar o validar una arquitectura; dictaminar el soporte de una combinación sin incidencia. |
| Implantación | Planificar un cambio, verificar un hito o preparar una entrega. |

Una consulta conceptual sin intervención no debería abrir las guías de IT Tech.

## Instalación local

1. Revisa los archivos. Con la carpeta [it-tech](.agents/skills/it-tech) bajo `.agents/skills/` de tu proyecto, conserva su estructura relativa. Si clonas este repositorio para probarlo, abre su raíz como carpeta principal.
2. En **Codex local**, conserva el [AGENTS.md](AGENTS.md) del ejemplo o incorpora su selector al tuyo sin sustituir políticas de seguridad. En **Work local**, añade la raíz como carpeta de origen y abre un chat nuevo en «Este equipo». No necesitas rellenar las instrucciones avanzadas del proyecto para este flujo. Para **Work en la nube**, consulta las [instrucciones opcionales del proyecto](docs/instrucciones-work.md).
3. Ejecuta los [casos de prueba](tests/pruebas.md) en chats nuevos y con datos ficticios. Comprueba en la actividad qué archivos se leyeron; una respuesta convincente por sí sola no acredita la activación.

En la prueba de Work local en Windows, Compatibilidad leyó la skill y Preventa desde el clon sin instrucciones avanzadas y Formación no abrió guías. La cuenta ya tenía una copia instalada de la skill; no quedó acreditada la carga automática de AGENTS.md ni que el clon por sí solo baste en una cuenta nueva. También se probó Codex de escritorio en Windows con casos ficticios. No se garantiza el mismo comportamiento en otras configuraciones, modelos o superficies. La instalación no concede acceso a documentación restringida ni autoriza compartir datos. Cuando afecte a la decisión, verifica la documentación oficial para las versiones exactas y marca lo que quede pendiente.
