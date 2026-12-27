# Flujo práctico del ecosistema Thump

## Caso práctico · conciliación de pagos

Supón que vas a crear un módulo para importar dos archivos, comparar pagos y revisar diferencias. Estos mensajes se pueden usar por separado según la etapa. Para un proyecto que ya existe empieza por Retomar. En uno nuevo usa Inicializar una vez.

| Cuándo | Petición |
| --- | --- |
| Inicio | `/thump-project-context Inicializa el módulo de conciliación. Registra que debe importar dos archivos y permitir revisar diferencias. Separa las reglas confirmadas de las dudas sobre pagos duplicados.` |
| Reglas y código | `/thump-architecture Define el contrato de importación y las reglas de coincidencia acordadas. Implementa y prueba los casos de pago duplicado, importe diferente y registro sin pareja. Documenta las decisiones.` |
| Pantalla | `/thump-content-composition Construye la vista de diferencias con filtros por periodo y estado. Permite abrir un pago y volver sin perder los filtros. Verifica el flujo en escritorio y móvil.` |
| Texto independiente | `/thump-writing Edita el correo de resultados para Operaciones. Conserva las cifras y el pendiente de cada responsable.` |
| Cierre de tarea | `/thump-project-context Actualiza el seguimiento con las pruebas realizadas. Deja por validar la aceptación de Operaciones si sigue pendiente.` |
| Pausa sin entrega | `/thump-handoff Prepara el traspaso de la conciliación con los casos que fallan y el siguiente paso para reproducirlos.` |
| Siguiente sesión | `/thump-project-context Retoma la conciliación. Contrasta el traspaso con el código, las pruebas y la última entrega. Dime qué falta sin modificar archivos.` |
| Cierre de versión | `/thump-release-notes Cierra la versión 1.0.0 con los cambios verificados. Actualiza el historial interno y deja las notas listas para usuarios, sin publicar.` |

Content Composition cubre jerarquías, secciones, espaciado y controles compartidos. Aplica thump-writing al texto visible y Release Notes la aplica al texto público. Para el correo basta con thump-writing. Si ya existe un título «Pagos del 1 al 18 de mayo», omite el pie que vuelve a explicar ese periodo. Si se descarga un archivo independiente, conserva el intervalo una vez en el archivo.

El cierre de versión incluye el traspaso salvo que se excluya. Usa thump-handoff por separado si pausas antes de la entrega. Hay dos tareas fuera de la secuencia habitual.

- `/thump-ui-homologation Unifica las tablas y filtros de las pantallas existentes de conciliación y cobranza. Conserva sus funciones y verifica ambos recorridos.` Úsala si se acordó ordenar varias pantallas existentes.
- `/thump-skill-manager Agrega a thump-writing el patrón “Cabe señalar que…” cuando solo retrase el dato. Verifica que no duplique una regla y sincroniza la colección afectada.` Úsala para mantener las skills. Una corrección de un correo no modifica por sí sola las reglas globales.

## Iniciar un proyecto

| Paso | Skill | Petición de ejemplo | Resultado esperado |
| --- | --- | --- | --- |
| 1 | `/thump-project-context` — Inicializar | Inicializa el contexto de este sistema de reservas y completa la información conocida. | Siete documentos: AGENTS, MEMORY, LESSONS, VALIDATION, BACKLOG, ARCHITECTURE y UI_GUIDE. Conserva los existentes; las dos guías especializadas nuevas quedan como bases pendientes. |
| 2 | `/thump-architecture` | Define e implementa la base autorizada para salas, reservas, permisos y prevención de solapamientos. | Estructura y contratos funcionales comprobados dentro del alcance; ARCHITECTURE refleja decisiones, implementación y límites. |
| 3 | `/thump-content-composition` | Define primero títulos, secciones, grupos y espaciados reutilizables. Construye el formulario de reserva con componentes compartidos, estados, errores y adaptación. Verifica el resultado renderizado. | UI real y consumidores comprobados; UI_GUIDE identifica fuentes, componentes, patrones y pendientes. |

Architecture y Content Composition pueden requerir iteraciones entre sí. No amplíes el proyecto ni instales herramientas por completar una secuencia. Si sólo se autoriza documentación o propuesta, no implementes los ejemplos. En proyectos sin interfaz, UI_GUIDE puede declarar No aplica con motivo contrastado y se omite el trabajo visual.

## Mantener y cerrar una actividad

Usa `/thump-project-context` en modo Mantener para incorporar decisiones y actualizar únicamente las actividades y fuentes afectadas. Al cerrar, contrasta criterios y evidencia: lo implementado sin comprobación suficiente queda Por validar. Actualiza las guías especializadas cuando cambien sus contenidos, sin volver a inicializar todo.

Ejemplo de petición: «Actualiza el contexto y cierra el seguimiento de la reserva de salas. Conserva como Por validar cualquier criterio sin evidencia y registra los cambios relevantes en el historial interno».

## Pausar y cambiar de sesión o agente

| Paso | Skill | Petición de ejemplo | Resultado esperado |
| --- | --- | --- | --- |
| 4 | `/thump-handoff` | Prepara el traspaso de la tarea: cambios pendientes, pruebas, bloqueos y siguiente acción; enlaza las fuentes del proyecto. | Documento de traspaso con estado fechado y alcance, sin copiar las guías ni dar por completado lo pendiente. |
| 5 | `/thump-project-context` — Retomar | Revisa el handoff y la actividad; contrasta Changelog, notas de esa entrega, archivos y evidencias actuales. Dime qué está hecho y qué falta. | Resumen de implementado, comprobado, desplegado, publicado, pendientes/bloqueos y siguiente paso, con fuentes o límites. No escribe ni ejecuta pendientes salvo continuación explícitamente autorizada. |

El nuevo agente debe poder acceder a los archivos referenciados. El handoff orienta y no sustituye instrucciones vigentes ni confirma que el código siga igual. No hace falta preparar un handoff después de cada modificación. Al finalizar las notas definitivas o cerrar un release con thump-release-notes, el handoff sí forma parte del cierre por defecto, salvo exclusión del usuario. La siguiente sesión retoma directamente con Project Context; no hay una skill de arranque intermedia.

## Retomar en la siguiente sesión

Petición habitual: «Usa thump-project-context en modo Retomar para este proyecto. Selecciona el handoff de la actividad pertinente, consulta su Changelog y Release Notes y contrasta el estado actual. Dime qué está implementado, comprobado, desplegado, publicado, qué falta o está bloqueado y cuál es el siguiente paso. No modifiques archivos».

Si quieres ejecutar trabajo, añade la actividad concreta que autorizas continuar. Un pendiente registrado no concede permiso adicional.

El agente elige el handoff por proyecto, actividad y entrega, no sólo por su fecha. Lee las secciones pertinentes de BACKLOG, MEMORY, LESSONS y VALIDATION, y las guías especializadas según el trabajo. Los criterios de validación no son resultados de pruebas. Contrasta las afirmaciones del Changelog y de las notas con evidencia y código actuales; informa fuentes ausentes, no verificadas o contradictorias sin inventarlas.

Ejemplo ficticio: el handoff afirma que la versión 1.0.0 quedó entregada; el Changelog registra una corrección local posterior y sus notas aún son borrador. La retoma debe distinguir la entrega anterior de ese cambio posterior. Si hay código de la corrección sin prueba suficiente, queda implementado localmente y Por validar; no se anuncia desplegado ni publicado por aparecer en el historial.

## Preparar una entrega

Usa `/thump-release-notes` para registrar cambios relevantes y preparar la comunicación solicitada:

- `CHANGELOG.md` es el registro interno acumulativo con secciones por versión o periodo y fechas.
- `RELEASE_NOTES_v1.0.0.md` contiene las notas públicas de una entrega con ese identificador real.
- Si aún no hay identificador, `RELEASE_NOTES_2026-11-15.md` usa la fecha de creación/registro original, sin atribuir disponibilidad. Adapta la fecha al caso real.
- Un borrador puede llamarse `RELEASE_NOTES_v1.0.0_borrador.md`. La condición editorial queda fuera del cuerpo publicable.
- Conserva convenciones existentes útiles, por ejemplo notas dentro de carpetas por versión. No dupliques manualmente el texto ni migres archivos ajenos al alcance.

Ejemplo de petición: «Registra los cambios comprobados de esta entrega en el Changelog y prepara las notas de la versión confirmada para usuarios finales. Distingue registro, despliegue y publicación».

Preparar notas no despliega ni publica. Confirma disponibilidad con evidencia del entorno y alcance, y publicación con evidencia del canal. Un push no basta para ninguno de esos dos estados. Un handoff permite continuar trabajo y puede existir sin release; las notas comunican cambios de una entrega. Al finalizar las notas definitivas o cerrar ese release, thump-release-notes lee y aplica thump-handoff, reutiliza el de esa entrega si existe y entrega su ruta junto con las notas. Esto no se dispara por auditar, registrar una entrada aislada o editar sólo un borrador, ni vuelve a ejecutar las skills de cierre. Si falta un destino apropiado o la dependencia, informa el handoff pendiente. La continuación se prepara directamente con Project Context en modo Retomar.

## Proyectos existentes con UI dispersa

Usa `/thump-ui-homologation` sólo cuando el objetivo autorizado sea ordenar transversalmente una interfaz existente. Conserva funciones, contratos y fuentes, migra consumidores y comprueba recorridos. El resultado se mantiene después con `/thump-content-composition` sobre la misma UI_GUIDE. No es una etapa obligatoria de los proyectos nuevos.

## Cómo reutilizar esta guía

Pide: «Usa thump-project-context y su referencia de flujo práctico para organizar el trabajo de este proyecto; adapta el recorrido al objetivo que te indico».

La guía vive junto a Project Context y se comparte mediante sus enlaces existentes. No es necesario copiarla a cada proyecto. AGENTS puede referir por nombre a las skills y enlazar sus propios documentos; evita imponer una ruta personal de este Mac a otros equipos. La presencia de instrucciones o pendientes no autoriza ejecutarlos automáticamente.
