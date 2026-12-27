# Sistema visual e implementación de interfaces

Convierte las decisiones visuales en elementos utilizables y una guía vinculada a su implementación. Las reglas pertenecen al proyecto; no impongas una marca, paleta, fuente, librería o framework universal. La salida no se limita a propuestas cuando el usuario ha autorizado construir.

## Delimitar y consultar

Lee AGENTS e instrucciones de frontend, MEMORY, LESSONS, VALIDATION y la actividad pertinente de BACKLOG si existen. Consulta UI_GUIDE, estilos, componentes y referencias visuales aprobadas; ARCHITECTURE gobierna límites técnicos. La ausencia de DESIGN.md o UI_GUIDE.md no convierte una aplicación existente en un proyecto nuevo.

| Solicitud | Resultado |
| --- | --- |
| Crear o ampliar UI y documentarla | Construir los tokens/componentes y el recorrido autorizados, comprobarlos y documentar lo efectivo. |
| Crear/actualizar sólo la guía | Inspeccionar fuentes y redactar documentación; no cambiar código ni rediseñar. En un proyecto sin implementación, distinguir decisiones definidas de elementos todavía por construir. |
| Auditar o proponer | Entregar hallazgos o propuesta; no editar producto ni documentación salvo que se solicite un informe. |

No amplíes el trabajo al resto de pantallas por detectar una inconsistencia. Anota el pendiente pertinente y sigue con lo autorizado. Si falta una decisión esencial, pregunta por ella y continúa lo independiente; no repitas preguntas ya resueltas en el brief.

## Apoyo principal: Impeccable

Descubre y lee la skill Impeccable disponible en la sesión. Sigue su contexto y playbook pertinentes: `document` para observar, `extract` para consolidar código autorizado, `new-work` para crear o ampliar, `audit` para comprobar calidad. Lee [references/impeccable-workflow.md](impeccable-workflow.md) al integrar esas capacidades con esta guía.

Las instrucciones del usuario prevalecen: UI_GUIDE.md es la entrada solicitada, la identidad aprobada se conserva y una tarea documental no activa un rediseño, una entrevista o generación de artefactos ajenos al alcance. No instales plugins, hooks ni paquetes por ejecutar esta skill. Si Impeccable no está disponible, dilo y aplica el proceso autocontenido de abajo; no finjas haberlo ejecutado ni bloquees tareas que sí puedas completar.

## Una guía, fuentes verificables

- UI_GUIDE.md es la entrada estable. Si ya existe MASTER.md, DESIGN.md u otra guía válida, conserva esa fuente; UI_GUIDE puede ser un índice con responsabilidades y enlaces precisos. No mantengas dos copias manuales de los mismos tokens. No renombres ni sustituyas archivos que otras herramientas consumen por rutina.
- En una consolidación autorizada, guarda la base, traslada detalles visuales desde AGENTS a la guía preservando su contenido y deja en AGENTS sólo la obligación de consultarla antes de tocar UI. Verifica los enlaces antes de retirar duplicados. Reglas de negocio permanecen en MEMORY; principios técnicos, en ARCHITECTURE.
- Separa **decisión aprobada**, **implementación observada**, **verificación realizada** y **pendiente**. Un color aislado en una pantalla no se convierte automáticamente en estándar. Si la guía contradice el código, registra la desviación; no cambies silenciosamente el estándar para justificarla.
- Los valores efectivos viven en tokens/temas/componentes. Documenta nombre, función, fuente y valor cuando ayude, con fecha de contraste; ante un cambio, actualiza fuente y referencias juntas. Las versiones exactas de dependencias se consultan en manifiestos y lockfiles.

## Base inicial creada por Project Context

thump-project-context puede haber creado UI_GUIDE.md como base pendiente o índice de fuentes vigentes. Su existencia no acredita decisiones aprobadas ni contenido suficiente. Contrasta su estado con las fuentes reales y complétala mediante cambios localizados dentro del alcance; añade las secciones pertinentes de tu plantilla sin sustituir el documento ni perder referencias. Sólo cambia el estado de lo que realmente se haya definido, implementado o comprobado.

## Construir y documentar

1. **Inventariar.** Localiza manifiestos/lockfiles, estilos, temas, fuentes, iconos, componentes compartidos y sus consumidores. Inspecciona la interfaz o capturas vigentes cuando existan. Distingue biblioteca instalada, utilizada, aprobada, heredada o propuesta; una importación no acredita aprobación.
2. **Resolver la base.** En un proyecto existente, preserva identidad y comportamientos. En uno nuevo, parte del propósito, usuarios, contenido y restricciones reales. Decide una solución coherente para la primera superficie autorizada; no impongas otra exploración visual si el usuario ya eligió una dirección.
3. **Aplicar primero el [contrato de composición](../SKILL.md#contrato-obligatorio-de-composición-para-interfaces).** En una implementación, resuelve y documenta las reglas de jerarquía, agrupación y espaciado que falten antes de crear o cambiar un elemento. Cuando ya estén definidas, reutilízalas. En una auditoría, registra las brechas sin corregir el producto.
4. **Construir cuando corresponda.** Implementa tokens, variantes y componentes necesarios y al menos un consumidor real del alcance solicitado. Reutiliza antes de ampliar; incorpora una librería sólo por una necesidad comprobada, revisando compatibilidad, licencia y costo. La guía por sí sola no satisface una petición de implementación. No crees un catálogo vacío ni instales otra biblioteca para un botón ya resuelto.
5. **Documentar lo efectivo.** Usa [assets/UI_GUIDE.md](../assets/UI_GUIDE.md) como estructura adaptable sólo si la guía no existe. En archivos existentes, edita secciones concretas; conserva referencias y decisiones. No copies una plantilla encima de la guía. Incluye rutas reales, variantes, estados y un ejemplo de uso del componente existente, sin duplicar toda su implementación.
6. **Comprobar.** Si cambió UI, prueba comportamiento, estados, teclado, foco y anchos relevantes; inspecciona la vista y los errores reales. Aplica las comprobaciones del proyecto. Haz una revisión conjunta, corrige lo material y confirma; no encadenes cambios estéticos sin un fallo concreto. Si no hay navegador o ejecución disponible, registra ese límite y deja la comprobación pendiente.
7. **Conectar la entrada.** Deja en AGENTS un enlace real a UI_GUIDE y la instrucción de consultar la guía y aplicar `thump-content-composition` antes de crear, modificar o revisar UI. Conserva las instrucciones ajenas y los enlaces a fuentes previas. Si AGENTS no existe, crea una entrada mínima con esa referencia, sin inventar reglas generales ni copiar detalles visuales; no inicialices los otros documentos por rutina. Comprueba este enlace como parte de la entrega.
8. **Cerrar el seguimiento.** Actualiza la actividad existente de BACKLOG con criterio, evidencia y alcance. Implementado sin comprobación suficiente queda por validar. No borres cerrados ni inventes aprobación. Actualiza VALIDATION/LESSONS sólo si cambian criterios o hay un fallo comprobado pertinente; no recrees los cinco MD si no forman parte de la solicitud.

## Prevenir dispersión desde la primera superficie

Construye la base compartida que el alcance actual necesita: tokens semánticos y componentes con variantes funcionales, rutas reales y consumidores identificados. Antes de modificar una fuente compartida, inspecciona sus usos y evita introducir otra definición del mismo patrón. No extraigas abstracciones para pantallas hipotéticas.

Aplica estas comprobaciones durante la creación y cada ampliación pertinente, sin esperar una homologación: selección/foco, carga, vacío, error, recuperación y éxito; conservación de entradas y prevención de dobles envíos cuando correspondan. Contrasta anchos relevantes, textos largos, teclado, zoom al 200 %, temas existentes y movimiento reducido según la superficie. Revisa apariencia y comportamiento en el navegador cuando esté disponible; no declares accesibilidad completa por un build o una captura.

Coordina con thump-architecture los límites de rutas/layouts, estado, datos y contratos de componentes. Documenta esos límites en ARCHITECTURE y las variantes y patrones efectivos en UI_GUIDE, con sus fuentes únicas y excepciones. No cambies reglas de negocio para resolver una diferencia visual.

thump-ui-homologation queda reservada para interfaces existentes cuya consolidación transversal sea el objetivo autorizado. Una inconsistencia aislada se resuelve aquí; detectar dispersión general no autoriza ampliar el cambio. Construir bien desde el inicio busca evitar esa intervención, sin garantizar que nunca sea necesaria.

## Coordinación y cierre

Usa las reglas de thump-project-context para retomar la actividad y cerrar con evidencia, sin reinicializar los documentos ni duplicar sus contenidos. Actualiza UI_GUIDE y seguimiento sólo donde cambió el resultado. Registra cambios relevantes con thump-release-notes dentro del alcance autorizado; las notas públicas corresponden a una entrega, no a cada edición. Un handoff enlaza superficies, fuentes compartidas, pruebas y pendientes sin volver a crear la guía.

## Contenido útil de UI_GUIDE

- **Identidad y alcance:** qué productos/superficies cubre, decisiones aprobadas y fuentes visuales vigentes.
- **Bibliotecas y recursos:** propósito, estado de uso/aprobación, ruta de configuración, licencias verificadas o pendientes; evitar opciones competidoras sin una razón documentada.
- **Tokens:** colores semánticos, tipografía y jerarquía, espaciado, densidad, tamaños, radios, sombras y movimiento. Conservar nombres/unidades del sistema; definir los valores reutilizables que la superficie necesita antes de implementar. Evitar escalas especulativas.
- **Componentes:** nombre, ruta, API o variantes necesarias, estados, accesibilidad, consumidores y cómo reutilizarlo. No declarar disponible un componente sólo propuesto.
- **Patrones:** formularios, navegación, carga, vacío, error, guardado, avisos y confirmaciones; adaptar al producto, sin incorporar reglas de negocio duplicadas.
- **Adaptación y calidad:** distribución, breakpoints observados, teclado/foco, contraste, zoom y movimiento reducido pertinentes, ejemplos comprobados y límites de la evidencia.
- **Excepciones:** alcance, motivo, decisión y seguimiento en BACKLOG; una excepción local no redefine todo el sistema.

## Entrega

Informa qué se construyó, qué se documentó, fuentes inspeccionadas y pruebas realmente ejecutadas. Verifica rutas, enlaces y preservación del trabajo anterior. Un build no acredita uniformidad visual; una captura no acredita accesibilidad completa. No declares una guía implementada donde sólo hay decisiones pendientes. La skill no publica ni autoriza cambios ajenos al alcance.
