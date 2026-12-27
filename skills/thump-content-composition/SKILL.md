---
name: thump-content-composition
description: Crea, corrige y audita interfaces y su sistema visual. Exige el contrato de composición antes de implementar títulos, subtítulos, secciones, grupos y paddings reutilizables. Mantiene UI_GUIDE.md, tokens, componentes, estados, accesibilidad y adaptación con apoyo de Impeccable. También organiza textos, gráficos, tableros, presentaciones y documentos.
metadata:
  version: "2.1.0"
---

# /thump-content-composition

Organiza cada pieza para que su destinatario pueda responder una pregunta o completar una tarea. Decide el orden, las relaciones entre elementos y la redacción con ese propósito. Para la apariencia, usa la guía vigente del proyecto o el tema indicado para esa pieza. Si el encargo solo pide estructura, entrega la composición al nivel de detalle solicitado.

## Texto visible

Al crear o editar texto de cualquier formato, lee y aplica `thump-writing` en modo integrado dentro de la misma revisión. En una auditoría limita el resultado a hallazgos. Respeta el alcance si se pidió solo estructura o se entregó texto cerrado. Si la skill no está disponible, elimina preámbulos y descargos genéricos sobre cortes, periodos o alcance. Conserva cada dato necesario una vez junto al título, filtro, cifra o acción, incluso en una exportación independiente. Mantén condiciones operativas, avisos obligatorios y ayudas accesibles. Comprueba el espacio y la lectura después de quitar texto.

## Elegir el alcance

- **Pantalla, componente, formulario o tablero interactivo.** Aplica en una sola pasada el contrato de composición y el [flujo de implementación y consistencia visual](references/interfaz.md). Lee ambos antes de editar. Incorpora la [guía de Impeccable](references/impeccable-workflow.md) cuando esté disponible. Conserva la identidad aprobada y revisa consumidores antes de cambiar una fuente compartida.
- **Sistema visual o guía.** Usa el mismo flujo para inventariar y documentar las decisiones, los tokens y los componentes. Si el encargo es solo documental, cambia únicamente la documentación solicitada. En una auditoría o propuesta, informa hallazgos sin editar salvo que se pida guardar el informe.
- **Presentación, documento, gráfico, banner o informe estático.** Aplica los criterios generales de composición y los del formato. No inicialices un sistema de interfaz por una pieza editorial. En entregas mixtas, aplica el contrato de interfaz solo a la parte interactiva.

## Contrato obligatorio de composición para interfaces

Al invocar `/thump-content-composition` sobre una interfaz existente, **revisa, corrige y verifica** por defecto. Usa la pantalla, componente o flujo indicado o inequívoco en el contexto. Si se pide construir, aplica el mismo contrato desde el primer elemento. Si se pide solo diagnóstico, propuesta o estructura, entrega las brechas y reglas propuestas sin editar archivos. Conserva los modos generales para los demás formatos.

**Antes de implementar cualquier elemento nuevo o modificar uno existente**, incluso un cambio pequeño, consulta `UI_GUIDE.md` o la guía equivalente, los estilos y componentes compartidos y las pantallas de referencia. Identifica las reglas que le corresponden. Si falta la guía, créala. Si está incompleta, define y documenta primero las reglas faltantes en la guía vigente. Establece estos tres aspectos antes de escribir la interfaz.

1. **Jerarquía y texto.** Define la función, nivel semántico, estilo tipográfico y separación de título de pantalla, encabezados de sección y subsección, subtítulos y ayudas. Mantén el mismo nivel y estilo para funciones equivalentes. Conserva un subtítulo solo si añade contexto útil. Elimina repeticiones, explicaciones obvias y los huecos que dejan. Preserva etiquetas accesibles, instrucciones necesarias, restricciones, errores y estados.
2. **Secciones y grupos.** Delimita cada sección por su propósito y especifica qué contiene y dónde termina. Mantén juntos etiqueta, control, ayuda y error, así como cada acción y su objeto. Separa grupos cuando cambia la subtarea y abre otra sección al cambiar de objetivo. No añadas títulos o tarjetas solo para crear separación.
3. **Espaciados reutilizables.** Declara por función el padding horizontal y vertical de página y contenedores, el espacio entre título y contenido, la distancia dentro de un grupo, entre grupos y entre secciones. Para cada función registra el token o estilo compartido, su valor o referencia resoluble, dónde se usa y cómo se adapta por tamaño de pantalla. La proximidad debe reflejar la relación entre elementos. Distingue el padding interior del espacio entre hermanos y asigna la separación a un solo responsable para evitar sumas accidentales.

**Condición para implementar.** Vincula cada elemento con su nivel de texto, sección, grupo y reglas de espacio aplicables. Si falta una regla o un valor reutilizable, detén la implementación del elemento. Define primero la regla en la guía y crea el token, estilo o patrón en la fuente compartida del proyecto. Después continúa con el elemento. Reutiliza lo que ya existe y evita valores locales aislados. Una excepción requiere justificar y documentar antes un patrón reutilizable. Si una restricción impide completar la guía o resolver una contradicción, informa qué decisión falta y qué parte queda pendiente.

Por ejemplo, si dos secciones consecutivas necesitan más aire, usa la separación de secciones del contenedor padre. Si no existe, defínela una vez para todas las secciones equivalentes antes de aplicarla. Evita sumar margen en una y padding en la siguiente.

**Comprobación obligatoria.** Contrasta la interfaz renderizada con la guía y con las pantallas equivalentes dentro del alcance. Verifica niveles, textos, límites, agrupación y medidas efectivas en los tamaños admitidos, con un título largo y con y sin contenido opcional. Corrige y vuelve a comprobar las diferencias. Si no puedes ver el resultado, separa lo comprobado en código de lo pendiente de verificación visual. Resume las reglas creadas o reutilizadas, las superficies verificadas y cualquier pendiente.

### Implementación y cierre de UI

Con el contrato resuelto, reutiliza los componentes y variantes del proyecto. Implementa los estados, la adaptación, el foco y la navegación por teclado pertinentes. Comprueba composición y funcionamiento juntos en la interfaz real. Registra lo efectivamente implementado, las fuentes y las pruebas en la guía y el seguimiento del proyecto según el [flujo de UI](references/interfaz.md). Si falta la guía, adapta la [plantilla de UI_GUIDE.md](assets/UI_GUIDE.md). Una base pendiente se completa por secciones sin sustituir las decisiones existentes.

## Elegir el modo de trabajo

- **Construir.** Identifica la audiencia, la pregunta o tarea principal y el medio de uso. Compón y entrega la pieza solicitada. En interfaces, completa primero el contrato de composición. En los demás formatos, resuelve la estructura durante la construcción.
- **Revisar.** Examina la pieza existente en el contexto en que se usa. Prioriza los hallazgos que cambian la interpretación, impiden completar una tarea o dificultan encontrar información. Para cada uno, identifica el elemento, explica qué ocurre al leerlo o usarlo y propone una corrección concreta. Una revisión solicitada como diagnóstico termina con los hallazgos.
- **Corregir.** Parte de la versión indicada. Distingue lo aprobado, lo que se pidió retirar y lo que debe cambiar. Revisa los elementos equivalentes dentro del alcance. Una corrección al título de una gráfica puede aplicar a sus pares. Cambiar el periodo de esa gráfica requiere conservar los periodos propios de las demás.

## Componer el primer borrador

Antes de elegir una plantilla, identifica la pregunta o tarea que la primera página, lámina o pantalla debe resolver. Busca en el material la relación que la hace comprensible. Puede ser un resultado con su referencia, una decisión con su evidencia o un pendiente con su acción. Para una secuencia, recorre los pasos en el orden en que se necesitan. Si basta una frase o un campo bien rotulado, úsalo.

Escoge qué elemento llevará el mayor peso y qué necesita cerca para entenderlo o usarlo. Dedica espacio a esa relación. Reserva un tratamiento equivalente para elementos que realmente deban compararse como pares. En un informe, un título descriptivo puede ubicar el tema y la primera frase comunicar el hallazgo. En una pantalla de trabajo, el registro pendiente y su control pueden ocupar la apertura. Usa el espacio, la alineación y el ancho de lectura para marcar ese orden antes de añadir tarjetas, colores o efectos.

Ajusta la densidad al uso. La apertura puede dejar aire alrededor de una comparación importante. En la zona de consulta, acerca etiquetas y valores, alinea cifras comparables y permite recorrer las filas con la vista. Coloca los detalles de marca donde identifiquen la pieza sin interferir con los datos, por ejemplo en el encabezado. Si al retirar la decoración se pierde la prioridad de lectura, refuerza primero la composición.

## Tomar las decisiones de composición

1. **Ordenar por la decisión del destinatario.** Define qué debería poder responder o hacer al terminar. Abre con el resultado, la comparación o la acción que necesita primero. En una pantalla de captura, respeta las dependencias entre campos. En una presentación, conserva la secuencia que permite entender el argumento. Coloca el detalle de respaldo donde pueda consultarse.

2. **Darle un trabajo a cada título y a cada texto.** Nombra las secciones con el vocabulario que reconoce la audiencia. Usa un título que exprese el hallazgo o la pregunta en un informe, y una etiqueta estable que permita encontrar una función en una interfaz. Retira preámbulos, rótulos duplicados, pies repetitivos y ayudas que describan lo evidente. Conserva instrucciones, estados, fuentes, restricciones de alcance y elementos obligatorios de una plantilla. Si la pieza se consultará sin expositor, incluye la explicación necesaria para entender el caso. Identifica los ejemplos hipotéticos como tales. Al editar, conserva la voz del autor y las frases que ya cumplen su función. Si un rótulo podría encabezar cualquier pieza («Análisis estratégico», «Resultados clave»), sustitúyelo por el tema concreto o retíralo. Una fecha de corte, una excepción o una convención poco evidente merece una explicación breve justo donde afecta la lectura.

3. **Poner el contexto junto al dato.** Una variación debe indicar qué cambió, en qué unidad, durante qué periodo y contra qué referencia. Aclara población o denominador cuando cambien la interpretación. Si falta la base, consulta la fuente disponible e identifica el dato pendiente. Distingue cero, dato ausente y valor estimado. Usa negritas, tamaño o posición para facilitar la lectura del valor y su explicación como una unidad.

4. **Agrupar por pregunta o tarea.** Reúne los elementos que una persona necesita comparar, explicar o usar en el mismo momento. En un formulario, coloca juntos la etiqueta, el control y su ayuda o error. Acerca la acción al objeto que modifica y la captura al paso que demuestra. Abre otra sección cuando cambie la pregunta, la etapa, la audiencia o la acción. Un dato de solo lectura puede ir en un resumen si vestirlo como campo sugiere que se puede editar.

5. **Usar el espaciado y la alineación para hacer visibles las relaciones.** Mantén menor distancia dentro del grupo que entre grupos. Alinea los elementos comparables y conserva márgenes y puntos de inicio reconocibles. Elimina huecos accidentales, como los de ayudas vacías. Da separación suficiente a secciones y tarjetas contiguas cuando sus límites se pierdan. Tras quitar contenido, redistribuye el espacio. Prueba títulos largos, saltos de línea, unidades que quedan solas y cifras que se recortan. Toma las medidas de la plantilla o del sistema de diseño vigente.

6. **Elegir la representación por su uso.** Usa texto para una conclusión breve, una tabla para consultar valores exactos, una gráfica para ver una tendencia o comparación, un diagrama para seguir pasos y decisiones y una captura para reconocer una operación real. Si dos indicadores contestan juntos la pregunta, colócalos en la misma vista. Si sus unidades o escalas impiden compararlos en un eje, usa paneles alineados con periodos coincidentes y escalas rotuladas. En diagramas, comprueba que cada flecha llegue al destino correcto. En capturas, da tamaño suficiente al detalle que la persona debe encontrar. Antes de añadir otra figura, enuncia la pregunta nueva que resolverá. Una tabla inmediatamente debajo de una gráfica sí puede estar justificada si permite consultar un valor exacto o verificar el denominador.

7. **Hacer que el énfasis tenga significado.** Decide qué debe verse primero, qué funciona como apoyo y qué estados necesitan distinguirse. Usa el acento, el peso y el contraste de manera coherente entre elementos equivalentes. Acompaña con una etiqueta los estados que puedan confundirse. Comprueba que una selección destaque únicamente lo seleccionado y que el resto siga pareciendo disponible. En tarjetas con imágenes, prueba los textos sobre portadas claras, oscuras y con texto incorporado. La paleta, las fuentes, los efectos y el tratamiento de imágenes dependen del proyecto.

8. **Elegir y ubicar los componentes según lo que la persona necesita hacer.** Mantén visibles las acciones indispensables y los filtros de uso frecuente. Despliega las opciones ocasionales y las fuentes de detalle donde se necesitan. Usa el mismo nombre y comportamiento para la misma tarea en pantallas equivalentes. Muestra los errores junto al dato que se debe corregir y explica cómo resolverlos. Si el detalle depende del cursor, comprueba también el acceso con teclado o toque cuando el medio lo requiera.

## Editar el texto dentro de la pieza

Lee el contenido completo antes de pulir frases. Conserva términos del destinatario, persona gramatical, hechos y matices. Repite el mismo nombre para el mismo indicador, estado o acción. Cambiar «renovadas» por «retenidas» solo para variar el vocabulario puede cambiar la métrica.

- **Apertura.** Sustituye el preámbulo por el hecho que la audiencia necesita. Si el título ya identifica el periodo y el tema, aprovecha la primera frase para explicar el hallazgo.
- **Interpretación.** Distingue observación, explicación e hipótesis. En un ejemplo ficticio, «Octubre registró 946 solicitudes frente a 1,000 en septiembre» permite calcular la diferencia. Afirmar que el servicio mejoró requiere evidencia sobre el servicio. Conserva una limitación cuando cambie lo que se puede concluir.
- **Pies y controles.** Explica en el pie lo que el lector difícilmente deduciría de la figura, como un periodo incompleto. Formula las acciones con un verbo y su objeto cuando pueda haber duda. «Guardar borrador» aclara qué sucederá al pulsar.
- **Cierre.** Termina en la última conclusión respaldada o en una acción que realmente corresponda al lector. Conserva la voz del autor y aplica la edición mínima que resuelva el problema.

## Aplicar al formato de entrega

| Formato | Decisión y comprobación |
| --- | --- |
| Presentación | Define qué debe entenderse en cada lámina. Conserva en pantalla la idea y la evidencia necesarias para reconstruirla. Usa las notas para lo que ampliará el expositor. Comprueba la lectura en proyección o al tamaño previsto y, si se compartirá, léela también sin narración. |
| Documento o PDF | Ordena los encabezados para que permitan localizar una respuesta. Mantén cada tabla, figura o captura cerca del párrafo que la interpreta. Revisa el archivo exportado a tamaño de lectura, incluidos cortes de página, etiquetas, unidades y capturas. |
| Tablero o informe de indicadores | Abre con la decisión que motiva la consulta. Agrupa métricas relacionadas y deja accesible el desglose de respaldo. Comprueba que una persona pueda identificar el valor, su unidad, el periodo y la comparación sin reconstruirlos a partir de varias secciones. |
| Interfaz o formulario | Recorre la tarea de principio a fin con contenido representativo. Comprueba que la persona pueda empezar, corregir y terminar en el contexto adecuado. Prueba el caso normal y los estados pertinentes de vacío, carga, error o solo lectura. Cuando haya vista previa, contrástala con el resultado final en los tamaños admitidos. |
| Gráfico, banner o pieza embebida | Revísala dentro del contenedor donde aparecerá. Decide si el título o pie ya está resuelto en el documento o pantalla. Conserva las etiquetas necesarias para interpretar la pieza y comprueba la lectura al tamaño real de inserción. |

## Patrones que conviene reconocer

| Situación | Cómo componerla | Cuándo cambia la decisión |
| --- | --- | --- |
| Un informe sirve para decidir y dar seguimiento. | Abre con el hallazgo y su referencia. Junto a la evidencia principal, muestra qué se puede revisar, cuántos casos entran y cómo llegar a ellos. Si el seguimiento usa criterios más estrictos, rotula su propia base. | En un procedimiento, empieza por el primer paso ejecutable. En una bandeja de trabajo, empieza por el registro que requiere atención y acerca su acción. |
| La pregunta depende de un límite o una meta. | Lleva ese umbral al eje, la banda o las categorías que lo hagan visible. Nombra exactamente al grupo de referencia. Usa etiquetas y, cuando haga falta, trazos o símbolos para distinguir series. | Un aumento o una disminución expresa dirección. Solo asígnale un juicio favorable o desfavorable cuando la regla del negocio lo justifique. |
| Hay varios gráficos, secciones o diapositivas posibles. | Da más espacio a la vista que responde la pregunta principal. Ordena las demás según la pregunta que resuelve cada una, como la dispersión, la evolución o la concentración por segmento. Usa un pie para explicar un convenio, un hallazgo o un corte parcial. | Cuando se trate de alternativas que deben compararse en igualdad, conserva el mismo tamaño, alineación y escala compatible. Con una sola pregunta resuelta, termina ahí. |
| Una pieza pasa de escritorio a móvil, proyección o impresión. | Conserva la secuencia de lectura y la relación entre evidencia y acción. Permite que dos columnas se apilen. Mantén visibles las cifras necesarias y reserva la interacción para ampliar. | En impresión, sustituye los controles que hagan falta por una referencia legible al anexo o al procedimiento. En una vista de captura, prioriza el campo activo, su ayuda y la siguiente acción. |

**El mismo material para dos tareas.** En este ejemplo ficticio, 120 de 800 pedidos llegaron tarde en la zona A y 40 de 500 en la B. Hay 27 expedientes por revisar entre 180 con trazabilidad completa.

- **Informe para decidir.** Abre con «El 15 % de los pedidos llegó tarde en la zona A, frente al 8 % en la B». Son 7 puntos porcentuales de diferencia. Coloca junto a la comparación las bases y un acceso al detalle si el lector necesita investigarlo. El bloque «27 expedientes por revisar» lleva su propia base de 180. En un informe de renovaciones, aplica el mismo criterio al pasar de toda la cartera a los pares que cumplen los requisitos para revisión.
- **Pantalla para corregir.** Abre con «27 expedientes por revisar». Muestra el identificador de cada expediente, el dato pendiente y la acción «Abrir para corregir». La comparación entre zonas pasa a segundo plano. Mantén la misma terminología al abrir el detalle.

## Resolver correcciones frecuentes

- **Una diapositiva saturada muestra «−5.4 %».** Retira el encabezado que repite el título. Conserva junto al porcentaje la métrica, el periodo y la base de comparación verificada. Si falta la base y de ella depende la conclusión, señálalo antes de afirmar qué significa.
- **Un editor tiene huecos, pero sus secciones se confunden.** Acerca cada ayuda a su campo, elimina el espacio reservado para ayudas vacías y aumenta la separación entre tareas. Un mayor margen global agravaría los huecos internos.
- **Una tabla de respaldo ocupa la primera pantalla.** Si la tarea es decidir en una reunión, empieza por la comparación y da acceso al desglose. Si la tarea es localizar un registro para corregirlo, conserva la tabla y la búsqueda a la vista.
- **Se solicita retirar un bloque o redistribuirlo.** Trabaja sobre la versión aprobada, conserva las exclusiones acordadas y recompón el espacio liberado. Comprueba que el siguiente ajuste de formato haya preservado la corrección anterior.

## Comprobar y entregar

Comprueba en la pieza terminada las preguntas pertinentes al encargo.

1. **Primera lectura.** ¿Qué pregunta responde la apertura o qué tarea se puede iniciar? Recorre solo títulos, etiquetas y elementos destacados. Si los rótulos podrían intercambiarse con los de otro proyecto, precisa el contenido. Verifica que se reconozca la prioridad incluso al quitar la decoración.
2. **Exactitud.** ¿Se pueden reconstruir las comparaciones? Contrasta gráfica, tabla y descarga cuando existan. Verifica bases, unidades, periodos, universo y grado de certeza. Revisa que los verbos expresen lo que la evidencia permite afirmar.
3. **Uso real.** ¿Se puede leer o actuar en el destino previsto? Prueba la pieza renderizada, proyectada o exportada a tamaño de uso. Elige un caso representativo y otro que fuerce la composición, por ejemplo un título largo, un error o una imagen con texto propio. Comprueba que la conclusión esencial sea accesible también en un medio estático cuando forme parte de la entrega.
4. **Alcance.** ¿La corrección conserva las decisiones aprobadas y las exclusiones anteriores? En modo construir o corregir, resuelve los fallos observados y vuelve a probar la parte afectada. Si faltó acceso al destino final, indica qué comprobaste y qué queda por verificar.

Entrega el resultado del modo solicitado. En la construcción o corrección, resume únicamente decisiones o límites que el usuario necesite conocer. En una revisión, presenta los hallazgos en orden de impacto con su ubicación, efecto y cambio propuesto.

## Encaje con Thump

Usa estas instrucciones directamente para una pieza puntual. Si el proyecto mantiene decisiones en `thump-project-context`, consulta las que afecten al encargo. Coordina los límites técnicos con `thump-architecture`. Resuelve composición, componentes y consistencia visual dentro de esta misma skill, con una sola guía y una sola comprobación final. Reserva `thump-ui-homologation` para una consolidación solicitada de varias superficies existentes.
