---
name: thump-release-notes
description: Mantiene CHANGELOG.md acumulativo para control interno y redacta Release Notes por versión o fecha listas para una página de actualizaciones, con fechas, novedades, mejoras y corrección de errores. Úsalo al registrar cambios, preparar una versión o auditar el historial. Al finalizar las notas de una entrega coordina su handoff. Separa implementación, disponibilidad y publicación; no publica ni despliega por sí solo.
metadata:
  version: "1.5.0"
---

# /thump-release-notes

Conserva una base factual de la evolución del proyecto y prepara su comunicación para usuarios finales. El Changelog registra fechas y modificaciones del código para auditoría y control interno. Las Release Notes contienen el texto que se puede colocar directamente en la página de actualizaciones del sistema. Una mejora descrita, un commit o una prueba local no acreditan su disponibilidad.

## Elegir modo y alcance

- **Registrar:** crear o actualizar las entradas del historial interno correspondientes al cambio autorizado.
- **Preparar:** redactar o actualizar un borrador de notas para una versión, periodo o conjunto de cambios identificado. Puede existir antes del lanzamiento, con su estado explícito.
- **Auditar:** consultar el historial, contrastarlo con las fuentes disponibles y reportar brechas. No editar archivos, corregir entradas ni actualizar estados si sólo se pidió revisión.

La petición determina el modo; no vuelvas a preguntarlo cuando sea claro. Una petición de propuesta o explicación no autoriza mantener el historial. Identifica proyecto, destinatarios y límites de la tarea. Un repositorio con varios productos no autoriza preparar versiones de todos. Aclara sólo una ambigüedad imprescindible que las fuentes no resuelvan y continúa lo independiente.

## Lectura y fuentes

Lee AGENTS y las instrucciones aplicables del área. Inventaría changelogs, notas, versiones y destinos existentes antes de escribir, incluidos variantes de nombre y enlaces simbólicos. Consulta lo pertinente de BACKLOG, MEMORY, LESSONS, VALIDATION, ARCHITECTURE y ADR, sin requerir que existan todos ni crearlos por rutina.

Identifica la base de comparación: entrada anterior, versión confirmada, etiqueta, rango de cambios, tarea o periodo. No adivines cuál fue el último lanzamiento ni asumas que todos los commits posteriores están disponibles. Si el alcance no se puede determinar, informa fuera del texto publicable qué referencia falta y conserva el material como borrador separado, sin sustituir las notas vigentes.

Contrasta las fuentes según la afirmación:

- Decisiones explícitas y reglas vigentes para el comportamiento aprobado.
- Código, diffs y configuración para la implementación observada.
- Pruebas y recorridos comprobados para la validación, con su entorno y alcance.
- Evidencia de entrega o despliegue para la disponibilidad en un entorno y población concretos.
- Confirmación del canal de destino para la publicación de una nota.

Los documentos históricos y los mensajes anteriores orientan la investigación, pero no sustituyen evidencia actual cuando pueda haber cambios. Un enlace inaccesible queda no verificado. No ejecutes suites, accedas a producción o consultes datos de clientes sólo para llenar una ficha: usa comprobaciones proporcionales y el alcance autorizado.

## Una base factual y dos lecturas

Reutiliza el registro y el formato vigentes. Al crear un historial nuevo, usa `CHANGELOG.md` acumulativo y un archivo de Release Notes por entrega, identificado por versión o fecha según la convención siguiente. Escribe únicamente en destinos adecuados y autorizados. No crees archivos vacíos ni carpetas para funciones futuras.

La base interna es la fuente de los hechos. Las notas son su selección y redacción para una audiencia. Vincula ambas mediante los identificadores o referencias del proyecto, manteniendo las correspondencias internas fuera del texto público. Evita dos historiales factuales que deban corregirse por separado.

**Un nombre de archivo no protege su contenido.** No guardes información interna en un repositorio o destino público. Si falta un destino privado apropiado, informa la limitación y prepara sólo el material publicable o el borrador permitido, sin volcar detalles internos en otro archivo del mismo destino.

Conserva estructura útil, idioma, identificadores, enlaces y convenciones de versión. No impongas versionado semántico, etiquetas o periodicidad. Markdown es la base cuando no se pidió otro formato. Genera HTML, una página de novedades o una adaptación para correo sólo si se solicita; una página local terminada no implica que esté alojada o publicada.

## Nombres y conservación por entrega

- **Historial interno:** `CHANGELOG.md` conserva las entradas de varias entregas bajo secciones con su versión o periodo y fecha. No generes un Changelog independiente por cada edición ni copies sus entradas en otro historial manual. Si se archiva por volumen, conserva una entrada estable y enlaces al historial anterior.
- **Notas con versión o nombre de release conocido:** usa `RELEASE_NOTES_<identificador>.md`, por ejemplo `RELEASE_NOTES_v1.2.0.md` o `RELEASE_NOTES_reservas-de-salas.md`. Conserva el identificador real del proyecto; no inventes versiones ni fuerces versionado semántico. Usa un nombre de archivo seguro, sin separadores de ruta; conserva el identificador original en el contenido si fue necesario adaptar el nombre.
- **Notas sin identificador de release:** usa la fecha de creación/registro original en formato `RELEASE_NOTES_AAAA-MM-DD.md`, por ejemplo `RELEASE_NOTES_2026-11-15.md`. La fecha del nombre no acredita disponibilidad ni publicación y no cambia por editar o consultar el archivo. Si hay dos entregas distintas el mismo día, añade un nombre descriptivo que las distinga; no las sobrescribas ni generes otra copia de la misma entrega.
- **Borradores:** identifica el estado fuera del cuerpo publicable, preferentemente con `_borrador` antes de `.md`, por ejemplo `RELEASE_NOTES_v1.2.0_borrador.md`. Trabaja sobre el mismo borrador. Al finalizar una nota nueva, retira el sufijo dentro del alcance autorizado sin conservar dos archivos vigentes con contenido equivalente. No reemplaces una nota publicada con un borrador pendiente ni trates el cambio de nombre como publicación.
- **Convenciones existentes:** conserva una estructura útil ya consumida por el proyecto, incluida `releases/v1.2.0/RELEASE_NOTES.md`, donde la carpeta identifica la entrega. No renombres, muevas ni dividas documentos existentes sólo por aplicar esta actualización de la skill. Si se autoriza una migración de nombre, conserva historial y ediciones, actualiza enlaces/consumidores y evita dos versiones vigentes del mismo texto. Esto también aplica cuando una nota inicialmente fechada recibe después un identificador de release.

El Changelog puede enlazar cada archivo de notas para mantener correspondencia. Las notas públicas no necesitan enlazar el registro interno. Una nota global existente no obliga a concatenar en ella las notas de todas las entregas; respeta su función y sus consumidores, sin mantener dos copias manuales del texto completo.

## Categorías y fechas en ambos documentos

Agrupa los cambios de cada versión bajo **Novedades**, **Mejoras** y **Corrección de errores**, en ese orden. Omite los encabezados sin contenido. Puedes organizar funciones dentro de esas categorías, sin sustituirlas por un listado técnico. Clasifica cada cambio una sola vez según su propósito principal; corregir una conducta defectuosa corresponde a Corrección de errores aunque requiera código nuevo. Un refactor sin efecto visible se conserva como mejora interna en el Changelog y no necesita anuncio público. Añade avisos de compatibilidad o retiros cuando afecten al lector, sin perder estas categorías.

Las fechas son obligatorias como información de control, con su significado explícito:

- **Fecha de registro:** cuándo se incorpora el cambio al historial. No se vuelve a fechar por consultar el archivo.
- **Disponible en producción desde:** cuándo se confirma su entrega para el alcance indicado. No se sustituye por la fecha de un commit, una prueba o el registro.
- **Fecha de publicación de la nota:** cuándo se publica el texto en el canal, sólo si se conoce. Es independiente de la entrega del software.

En las Release Notes incluye la fecha por versión o actualización: usa la de disponibilidad en producción cuando esté confirmada, o la de registro correctamente rotulada si es la única conocida. La fecha de registro no autoriza a anunciar como disponible un cambio sin entrega confirmada. En el Changelog conserva también las fechas por cambio, si difieren de las de la versión. Si falta una fecha necesaria, señálala como pendiente en el registro interno y en la entrega al solicitante; no inventes una ni dejes marcadores editoriales dentro de un texto presentado como listo para publicar.

## Apoyo de escritura

Para las Release Notes, lee y aplica `thump-writing` en modo integrado antes de entregar el texto. Si falta, aplica `humanizer:humanizer` cuando esté disponible. Haz una sola revisión. Omite descargos genéricos de fecha, periodo o alcance y conserva la fecha de la entrega una vez en el encabezado. Integra una restricción que cambie el uso junto a la función afectada. Conserva en el Changelog fechas y límites de la evidencia. Devuelve únicamente su redacción final en el cuerpo publicable, sin análisis de estilo, borradores intermedios o comentarios del agente. Conserva fechas, alcance, restricciones y pasos de uso. Simplificar el lenguaje no permite inventar beneficios ni eliminar una condición necesaria.

Si falta una herramienta de redacción, aplica los criterios de esta guía y señala la limitación fuera de la nota pública. No atribuyas revisiones a herramientas que no utilizaste.

## Verificar los cambios del Changelog

Realiza esta revisión directamente con las fuentes del proyecto. No requiere otra skill ni un conector específico. En modo Auditar, usa los mismos pasos sin editar el historial.

1. **Compara el antes y el después.** Revisa el diff del alcance acordado y las partes pertinentes de los archivos afectados. Distingue los cambios locales de los incluidos en la versión. Si no hay Git, compara las versiones disponibles o usa la evidencia entregada. Cuando falte la base, describe sólo lo observable e identifica qué falta para comprobar el cambio.
2. **Sigue el comportamiento.** Identifica la acción que inicia el flujo, los requisitos o permisos, la regla que cambió y el resultado. Revisa las funciones, consumidores, datos, configuración y casos límite que puedan alterar ese resultado. Para una corrección, identifica cuándo se producía el error y qué lo evita ahora. Si sólo cambió la documentación o la configuración, registra el cambio real.
3. **Vincula cada afirmación con su evidencia.** Cita la ruta y la función, sección o regla pertinente. Enlaza el diff, commit o prueba si existe. Distingue lo observado en el código de lo comprobado al ejecutarlo. Para cada validación registra el caso, el resultado, el entorno y la fecha conocidos. Si las fuentes se contradicen, conserva la discrepancia y el paso pendiente para resolverla. Exige evidencia propia para afirmar disponibilidad o publicación.
4. **Integra los hallazgos en la entrada correspondiente.** Conserva su ID, las fechas, el contexto previo y las ediciones manuales. Comprueba que otra persona pueda reconstruir qué cambió y cómo se verificó. Evita copiar el código o generar un manual paralelo. Limita la revisión al alcance autorizado, sin crear otros documentos ni modificar las instrucciones del proyecto por rutina.

## Relación con las otras guías

- `thump-project-context` conserva reglas, lecciones, validación y actividades. Enlaza sus entradas pertinentes; el changelog no es otro backlog ni otra copia de MEMORY.
- `thump-architecture` conserva estructura, contratos y decisiones técnicas. Enlaza ARCHITECTURE o el ADR aplicable sin reproducir su contenido completo.
- thump-content-composition y thump-ui-homologation conservan el estándar visual en UI_GUIDE; enlaza la fuente pertinente desde el registro interno sin llevar esos detalles a las notas públicas.
- El cierre de thump-project-context puede pedir registrar cambios relevantes. Reutiliza el historial y los IDs; no reinicialices contexto ni generes notas por cada edición. Un push no acredita despliegue ni publicación.
- `thump-handoff` transfiere trabajo entre sesiones, incluso sin un release. Puede enlazar las entradas internas y notas pertinentes; no copies el handoff en el historial ni los pendientes de trabajo en las notas públicas. Mantén ambas skills separadas; al finalizar la preparación de las notas de una entrega o cerrar el release, aplica automáticamente thump-handoff según el procedimiento de cierre de abajo, salvo exclusión del usuario.
- Si una discrepancia pertenece a esas guías, señálala y referencia el seguimiento existente. No cambies una regla, una decisión, el código o el estado de una actividad como efecto lateral de redactar notas.

Trabaja con los documentos disponibles si esas skills no están instaladas. No declares que una regla está implementada porque la guía la describe.

## Registro interno

Agrupa entradas por resultado o cambio de comportamiento, no por llamada, archivo o intento del agente, dentro de las tres categorías comunes. Registra también los cambios internos relevantes aunque no ameriten anuncio. Conserva IDs existentes; asigna uno estable cuando facilite seguir el cambio entre versiones y evidencias.

Cada entrada permite identificar:

| Información | Contenido esperado |
| --- | --- |
| Cambio y motivo | Qué cambió respecto a la base y qué necesidad atiende |
| Modificación del código | Archivos, componentes o funciones afectados y qué se modificó en ellos; enlazar el diff, commit o PR real cuando exista |
| Alcance | Producto, módulo, entorno, plataforma y usuarios o roles afectados |
| Fechas | Registro, disponibilidad y publicación diferenciados, cuando se conozcan |
| Entrega | Estado de implementación y disponibilidad para el alcance confirmado |
| Validación | Qué se comprobó, resultado, fecha y referencia; qué sigue sin verificar |
| Uso e impacto | Acceso a la función, requisitos, compatibilidad y acción necesaria |
| Referencias | Tarea, cambio de código, regla, decisión o evidencia pertinente |
| Comunicación | Borrador, revisada, aprobada si consta, publicada o corregida |

Cada entrada pertenece a una categoría e incluye fecha de registro y modificación concreta. Describe el comportamiento anterior, el cambio de código y el resultado esperado o comprobado, distinguiendo ambos. Evita entradas como «se mejoró el backend» sin identificar la modificación. Si no hubo cambio de código, registra el cambio documental o de configuración real sin inventar archivos o funciones.

Añade autor, responsable, aprobador, riesgos o reversión cuando sean pertinentes y conocidos. No infieras aprobación del autor del commit. No inventes datos para completar la tabla. Una fecha desconocida permanece pendiente; una fecha de commit no sustituye la de disponibilidad. Usa la zona horaria del proyecto o del usuario y conserva la precisión disponible. Las referencias de código deben existir o quedar expresamente no verificadas en el registro interno; evita reproducir bloques extensos de código.

Implementación, validación, disponibilidad y comunicación son dimensiones independientes. Distingue trabajo propuesto, implementación local, entorno de pruebas, entrega parcial o general y retiro o reversión. Un cambio desplegado con validación insuficiente debe conservar ambos hechos. Una nota puede seguir en borrador aunque el cambio ya esté disponible.

## Registrar sin perder el historial

1. Identifica la entrada o versión existente y conserva una base o diff antes de editar, en la evidencia autorizada de la tarea.
2. Contrasta el cambio y sus estados con las fuentes pertinentes. Separa hechos, propuestas, hipótesis y dudas.
3. Añade la entrada o actualiza el cambio ya registrado. Mantén el ID y enlaza las referencias en vez de repetir informes completos.
4. Conserva reversiones, retiros y correcciones con fecha, motivo conocido y antecedente. No borres un cambio porque dejó de estar vigente.
5. Revisa el diff: sólo deben cambiar entradas justificadas. Sin hechos nuevos, no añadas duplicados ni actualices fechas por mera consulta.

No uses una operación documental para modificar historial de Git, crear etiquetas o realizar un lanzamiento.

## Preparar notas para usuarios

Selecciona los cambios relevantes del alcance acordado. Un cambio exclusivamente interno puede quedar fuera de la nota, conservándose en el registro. Una corrección pequeña puede explicarse en una línea; una función nueva puede necesitar un ejemplo o un recorrido breve.

Entrega contenido listo para copiar o renderizar en la página de actualizaciones de cualquier sistema: título o versión, fecha rotulada, categorías aplicables y explicación de los cambios. El cuerpo debe entenderse por sí mismo. Excluye rutas de archivos, nombres de funciones, detalles de backend o frontend, hashes, PR, instrucciones para agentes y referencias a AGENTS, MEMORY, VALIDATION, ARCHITECTURE u otros documentos internos. No incluyas preámbulos como «aquí están las notas», explicaciones de cómo se redactaron ni listas de documentos necesarios para leerlas. Un enlace a ayuda pública sólo se incluye si aporta al uso y el contenido sigue siendo comprensible sin abrirlo.

Encabeza la versión con su nombre o identificador vigente, la fecha explícita de registro o disponibilidad en producción y el alcance de acceso que el usuario necesite conocer. Si falta confirmación de entrega o recorrido, mantén el cambio en un borrador separado. Comunica **borrador no publicado** y los pendientes en el nombre, metadatos externos o respuesta de entrega, fuera del cuerpo que se copiaría a la página. No reemplaces la versión vigente ni presentes un borrador incompleto como listo para publicación. No mezcles cambios pendientes con novedades ya utilizables ni inventes una fecha de lanzamiento.

Cada nota debe responder lo que aplique:

- **Qué cambió:** un título concreto y el comportamiento visible.
- **Para quién está disponible:** plataforma, entorno, rol o condición de acceso confirmada.
- **Cómo utilizarlo:** ubicación real y pasos mínimos comprobados. Si no se verificó el recorrido, conserva esa limitación en la revisión del borrador y no presentes los pasos como comprobados.
- **Qué necesita hacer el usuario:** actualizar, activar, migrar, cambiar una configuración o ninguna acción, sólo cuando se conozca.
- **Qué debe tener en cuenta:** compatibilidad, restricciones y límites que afecten su uso.

Un recorrido puede confirmarse mediante una comprobación pertinente, una indicación explícita y vigente del usuario o documentación vigente del producto cuyo alcance se haya contrastado. Registra el origen en la revisión interna y no lo atribuyas a una prueba propia. Si hay contradicciones o una fuente sólo describe un objetivo futuro, resuélvelas antes de presentar los pasos como utilizables.

Usa los encabezados **Novedades**, **Mejoras** y **Corrección de errores**, omitiendo los vacíos. En cada punto nombra la función con los términos que ve el usuario. Explica una corrección por el problema que deja de ocurrir y una mejora por el cambio observable. Las rutas de navegación de la interfaz y los atajos de uso sí son pertinentes; los detalles internos de implementación quedan en el Changelog. Escribe en lenguaje natural y sustituye «se optimizó el sistema» por el resultado concreto respaldado. No prometas velocidad, precisión, ahorro o reducción de errores sin una medición pertinente. Aplica Humanizer al texto terminado y comprueba después que no alteró los hechos.

Revisa explícitamente el contenido que saldrá: excluye secretos, datos personales o de clientes, rutas internas, enlaces privados y detalles técnicos sensibles. Una nota pública puede informar una corrección de seguridad sin divulgar información que facilite su explotación. Las capturas y ejemplos deben ser apropiados para la audiencia y no exponer datos reales sin autorización.

Preserva las ediciones editoriales manuales. Si contradicen los hechos disponibles, presenta la discrepancia antes de sustituirlas o tratarlas como una nueva regla. Una corrección de una nota publicada conserva su antecedente y se identifica como actualización; no reescribas el pasado como si el texto anterior nunca hubiera existido.

Preparar el texto no autoriza enviarlo, modificar un sitio externo ni marcarlo como publicado. Realiza esas acciones sólo con autorización aplicable y herramientas disponibles; confirma el resultado en el destino antes de registrar la publicación.

## Finalizar una entrega con handoff

Al finalizar la preparación de las notas definitivas de una entrega identificada o cerrar un release, lee y aplica `thump-handoff` como parte de esa misma tarea, salvo que el usuario lo excluya. No necesitas pedir de nuevo autorización para preparar el traspaso. Es coordinación del agente durante la tarea; no instala hooks, vigilancia ni procesos en segundo plano.

1. Completa y comprueba el registro y las notas del alcance autorizado. No hace falta que el despliegue o la publicación estén terminados para preparar el traspaso: conserva sus estados reales y sus próximos pasos sin anunciar una entrega inexistente.
2. Descubre y lee la skill de handoff y su fuente original. Localiza el handoff de esa misma entrega, si existe, y el destino interno autorizado o establecido por el proyecto. Reutilízalo con cambios localizados y conserva antecedentes y ediciones manuales. Una ejecución repetida sin hechos nuevos no crea otro archivo, cambia fechas ni reescribe el traspaso.
3. Crea o actualiza el handoff con identificador de entrega, objetivo, estado actual, cambios pendientes, evidencia y límites de las comprobaciones, bloqueos y siguiente acción. Enlaza el Changelog y las notas, sin copiar sus contenidos ni insertar datos internos en el texto público. Conserva las condiciones de destino de thump-handoff: no vuelvas a preguntar si el destino ya está autorizado; si falta un dato imprescindible, pregunta sólo por ese dato. No vuelques el traspaso en un destino público por cercanía a las Release Notes.
4. Comprueba los enlaces y entrega las rutas de registro, notas y handoff, distinguiendo guardado, validación, despliegue y publicación. Si la dependencia falta o el traspaso no puede guardarse en un destino apropiado, declara el handoff pendiente; no afirmes que se ejecutó ni que el cierre documental quedó completo.

Esta conexión no se activa al auditar, proponer reglas, registrar una entrada aislada del Changelog ni preparar o corregir sólo un borrador o una edición editorial. Tampoco se activa si se pidió expresamente sólo las notas o sin handoff. La siguiente sesión usa directamente thump-project-context en modo Retomar sobre el handoff y las fuentes pertinentes. thump-handoff no debe volver a ejecutar esta skill ni el cierre completo de Project Context para producir el traspaso.

## Auditar

Contrasta el alcance solicitado con el registro y las notas. Busca cambios sin respaldo, fechas ausentes o incompatibles, categorías incorrectas, duplicados, disponibilidad exagerada, reversiones omitidas, modificaciones de código no identificadas, pasos de uso no comprobados y divergencias entre ambas lecturas. Revisa que las Release Notes puedan publicarse sin quitar instrucciones internas o comentarios de elaboración. Un rango de Git demuestra cambios de código, no cobertura completa de todas las decisiones o entregas.

Entrega cada hallazgo con ubicación, afirmación observada, evidencia o límite de comprobación, consecuencia y corrección recomendada. Distingue error confirmado de dato no verificable. No declares que «todo está correcto» cuando faltan fuentes necesarias. Mantén los archivos y servicios sin cambios en este modo.

## Estructuras mínimas

Úsalas sólo si el proyecto no tiene un formato útil. Los textos entre corchetes son campos de la plantilla: complétalos con hechos, identifícalos como pendientes u omite los opcionales; no los presentes como evidencia.

### Changelog interno

```markdown
## [Versión o periodo vigente]

Fecha de registro: [fecha conocida]

### Novedades

#### [Identificador y título del cambio]

- Fecha de registro del cambio: [fecha conocida]
- Cambio y motivo: [resultado respecto a la base]
- Código modificado: [archivos o componentes reales y modificación concreta]
- Alcance: [producto, módulo, entorno y usuarios]
- Implementación y disponibilidad: [estados y alcance confirmados]
- Validación: [resultado, fecha y referencia; límites pendientes]
- Uso e impacto: [recorrido, requisitos o cambios necesarios]
- Referencias: [fuentes pertinentes]
- Comunicación: [estado de la nota; canal y fecha si están confirmados]

### Mejoras

[Entradas pertinentes con las mismas fechas y campos.]

### Corrección de errores

[Entradas pertinentes con las mismas fechas y campos.]
```

### Nota pública

```markdown
## [Versión o nombre vigente]

Disponible en producción desde: [fecha confirmada]

### Novedades

#### [Función nueva con el nombre visible para el usuario]

[Qué cambia, para quién y cómo empezar a utilizarlo.]

### Mejoras

[Mejora observable y acción del usuario si corresponde.]

### Corrección de errores

[Problema que deja de ocurrir, explicado al usuario.]
```

Omite categorías vacías y campos opcionales que no aporten. La línea de disponibilidad de la plantilla pública sólo se usa con confirmación real; si sólo se conoce el registro, sustitúyela por `Fecha de registro:` con esa fecha, sin atribuir disponibilidad. Los pendientes de un borrador se entregan fuera del cuerpo publicable. Estas estructuras no autorizan a inventar contenido para llenar secciones.

## Uso entre agentes y mantenimiento

El nombre interno es `thump-release-notes`. Puede invocarse como `$thump-release-notes` en Codex o `/thump-release-notes` en Claude Code, según el cliente y su descubrimiento de skills. Usa herramientas equivalentes realmente disponibles, sin asumir conectores o funciones de otra aplicación.

Una instrucción aprobada de AGENTS puede pedir revisar el historial al cerrar cambios relevantes, mediante una referencia a esta skill. Añade o modifica esa instrucción únicamente cuando la tarea autorice integrar el procedimiento en el proyecto. Su existencia no instala vigilancia continua ni garantiza capturar trabajo realizado fuera de ese procedimiento.

## Comprobar y entregar

- Verifica que el Changelog sea el registro acumulativo principal y que cada nota se identifique por release o fecha, sin duplicados vigentes ni renombrados ajenos al alcance. Comprueba sufijos de borrador y enlaces internos cuando correspondan.
- Verifica alcance, fechas rotuladas, categorías, disponibilidad, redacción y correspondencia entre registro y nota. Comprueba las referencias existentes en el Changelog. Señala fuentes inaccesibles y recorridos no comprobados fuera del texto público.
- Comprueba que las Release Notes sean contenido para usuarios listo para una página de actualizaciones, sin tecnicismos internos, referencias de trabajo ni comentarios editoriales. Confirma la revisión con Humanizer o declara la falta de esa dependencia fuera del documento público.
- Comprueba que cada entrada del Changelog indique la fecha de registro, la modificación concreta y su evidencia o el dato pendiente. Distingue el resultado esperado, el comprobado y el disponible para los usuarios.
- Comprueba conservación de IDs, antecedentes, reversiones y ediciones ajenas. Una repetición sin hechos nuevos debe dejar los documentos iguales.
- Auditar sólo reporta. Registrar o preparar sólo modifica los destinos documentales autorizados. No cambies otros documentos por rutina.
- Para una entrega documental, revisa contenido, enlaces y diff; para HTML, revisa también su lectura y presentación. No ejecutes builds o pruebas de producto sin una razón pertinente.
- En una finalización de entrega, comprueba que se aplicó thump-handoff o informa la exclusión del usuario o el impedimento concreto, sin duplicarlo.
- Informa entradas creadas o actualizadas, archivos conservados, notas preparadas, handoff de la entrega y pendientes. Distingue documento guardado, validación disponible, cambio entregado y nota publicada.

El historial aporta trazabilidad para revisión interna. No lo presentes como bitácora inmutable, prueba de autoría completa ni certificación de auditoría. Esta skill no despliega, migra datos ni publica automáticamente.
