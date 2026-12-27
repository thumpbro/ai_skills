# Instrucciones de {{PROJECT_NAME}}

Propósito: orientar el trabajo y conservar contexto entre iteraciones.
Alcance: este proyecto y las instrucciones específicas de sus subcarpetas.
Última actualización relevante: {{DATE}}.

## Orden de consulta

1. Lee este archivo y las instrucciones aplicables del área.
2. Consulta la actividad pertinente de [BACKLOG.md](BACKLOG.md).
3. Lee las reglas de [MEMORY.md](MEMORY.md) y las lecciones pertinentes de [LESSONS.md](LESSONS.md).
4. Define la comprobación con [VALIDATION.md](VALIDATION.md).
5. Antes de cualquier trabajo de UI, consulta [UI_GUIDE.md](UI_GUIDE.md). Al crear o modificar una interfaz aplica `thump-content-composition` desde el primer elemento. Completa primero las reglas de composición que falten en la guía y en los estilos compartidos. Después implementa y comprueba el resultado. En auditorías solo informa hallazgos. Si declara No aplica, contrasta si el nuevo alcance incorpora interfaz.
6. Antes de trabajar en arquitectura, contratos, datos, dependencias o principios técnicos, consulta [ARCHITECTURE.md](ARCHITECTURE.md). Si es una base pendiente, desarrolla su contenido con thump-architecture dentro del alcance autorizado.

Las guías especializadas deben enlazar sus fuentes efectivas. AGENTS no contiene estilos, catálogos de componentes ni detalles de arquitectura. Vuelve a consultar si cambian alcance, instrucciones o contexto; los nombres de archivo no garantizan su carga automática.

## Forma de trabajar

Delimita el resultado, conserva el trabajo previo y comprueba fuentes antes de modificar. Distingue aprobado, implementado y verificado. Una tarea local no autoriza publicación ni acciones externas adicionales. Consulta y actualiza BACKLOG al comenzar y cerrar actividades, sin cambiar estados o fechas cuando no hay hechos nuevos.

## Retomar y cerrar trabajo

Usa thump-project-context en modo Retomar: selecciona el handoff de la actividad o entrega, consulta BACKLOG y las entradas pertinentes del Changelog y sus Release Notes, y contrasta archivos, rama y cambios actuales sin sobrescribirlos. Lee sólo las reglas, guías y evidencias aplicables. Distingue implementado, comprobado, desplegado, publicado, pendientes/bloqueos y siguiente acción con fuentes o límites explícitos. Retomar por sí solo no ejecuta ni autoriza tareas del backlog.

Al cerrar, compara el resultado con el criterio y actualiza sólo las fuentes afectadas. Lo implementado sin evidencia suficiente queda Por validar. Registra cambios relevantes con thump-release-notes en un destino apropiado; prepara notas para una entrega autorizada. Un push no acredita despliegue ni publicación. Al finalizar las notas definitivas o cerrar un release, thump-release-notes aplica thump-handoff por defecto, salvo exclusión del usuario; reutiliza el traspaso si ya existe. Para otras pausas, usa thump-handoff cuando se solicite o forme parte del alcance. Enlaza las fuentes y conserva el trabajo pendiente. La siguiente sesión continúa directamente con thump-project-context en modo Retomar, sin duplicar el historial.

## Skills especializadas

- thump-architecture construye o mantiene estructura y contratos en ARCHITECTURE.md.
- thump-content-composition construye y extiende UI en UI_GUIDE.md y sus componentes efectivos desde el inicio.
- thump-ui-homologation se reserva para consolidaciones autorizadas de interfaces existentes; comparte UI_GUIDE.md y no es un paso obligatorio.

Lee la skill pertinente si está disponible; su nombre no garantiza disponibilidad ni ejecución. No dupliques reglas entre documentos ni supongas carga automática en otro cliente.

## Mantenimiento documental

- Instrucciones generales y referencias: AGENTS.md.
- Reglas de negocio y decisiones de producto: MEMORY.md.
- Fallos y prevención: LESSONS.md.
- Criterios y métodos de comprobación: VALIDATION.md.
- Trabajo pendiente, avance y cierres con evidencia: BACKLOG.md.
- Sistema visual y componentes: UI_GUIDE.md.
- Estructura y principios técnicos: ARCHITECTURE.md.

Actualiza sólo lo afectado. Conserva IDs, decisiones e historial; enlaza cada fuente principal. Los detalles técnicos y visuales permanecen en sus guías. Guarda una base y revisa el diff antes de dar por terminada una modificación documental.
