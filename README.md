# IT Tech 2.1.1

Skill en español para ingenieros de virtualización, backup y almacenamiento. Organiza el diagnóstico, la preventa y la implantación a partir del entregable que pide el técnico. La lectura sigue siendo el comportamiento por defecto. IT Tech 2.1.0 añade [operación supervisada](.agents/skills/it-tech/references/operacion-supervisada.md) para cambios administrativos acotados que el técnico ordene explícitamente. Usa herramientas autorizadas del propio chat; no instala un ejecutor ni concede acceso o permisos. Si la plataforma o el proyecto es de solo lectura, prepara la intervención sin ejecutarla.

| Ruta | Cuándo usarla |
| --- | --- |
| Diagnóstico | Investigar síntomas, contrastar evidencia o redactar un escalado. |
| Preventa | Comparar, dimensionar o validar una arquitectura; dictaminar el soporte de una combinación sin incidencia. |
| Implantación | Planificar un cambio, verificar un hito o preparar una entrega. |
| Operación supervisada | Ejecutar una acción administrativa explícita, con destino y alcance comprobados. |

Una consulta conceptual sin intervención no debería abrir las guías de IT Tech.

## Instalación local

1. Revisa los archivos. Con la carpeta [it-tech](.agents/skills/it-tech) bajo `.agents/skills/` de tu proyecto, conserva su estructura relativa. Si clonas este repositorio para probarlo, abre su raíz como carpeta principal.
2. En **Codex local**, conserva el [AGENTS.md](AGENTS.md) del ejemplo o incorpora su selector al tuyo sin sustituir políticas de seguridad. En **Work local**, añade la raíz como carpeta de origen y abre un chat nuevo en «Este equipo». No necesitas rellenar las instrucciones avanzadas del proyecto para este flujo. Para **Work en la nube**, consulta las [instrucciones opcionales del proyecto](docs/instrucciones-work.md).
3. Ejecuta los [casos de prueba](tests/pruebas.md) en chats nuevos y con datos ficticios. Comprueba en la actividad qué archivos se leyeron; una respuesta convincente por sí sola no acredita la activación.

### SSH por contraseña: preparación única por equipo

Si vas a usar SSH por contraseña, prepara Paramiko una sola vez por equipo siguiendo la [guía incluida](.agents/skills/it-tech/references/ssh-runtime.md). Necesitas Python 3.10+ y acceso autorizado a PyPI. Importar la skill no ejecuta el instalador ni modifica Python global. En la primera petición que necesite este entorno, IT Tech comprueba si está listo y te indica qué falta antes de conectar o abrir PwPush. Si ya está listo, sigue sin avisos. Para el resto de usos no hace falta instalarlo.

En la prueba de Work local en Windows, Compatibilidad leyó la skill y Preventa desde el clon sin instrucciones avanzadas y Formación no abrió guías. La cuenta ya tenía una copia instalada de la skill; no quedó acreditada la carga automática de AGENTS.md ni que el clon por sí solo baste en una cuenta nueva. También se probó Codex de escritorio en Windows con casos ficticios. No se garantiza el mismo comportamiento en otras configuraciones, modelos o superficies. La instalación no concede acceso a documentación restringida ni autoriza compartir datos. Cuando afecte a la decisión, verifica la documentación oficial para las versiones exactas y marca lo que quede pendiente.

La instalación y el diagnóstico por SSH de solo lectura se verificaron en Work local y Codex local en Windows. En Codex también se comprobó el cambio reversible de un fichero temporal en un ESXi aislado. Esto no acredita operación en producción, otros appliances ni Claude. Al actualizar, revisa las reglas de tu proyecto: una prohibición local de escribir sigue prevaleciendo.
