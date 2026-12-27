---
name: thump-ui-homologation
description: Reconstruye desde el código y homologa la UI y UX de sistemas ya construidos, aunque no tengan brief ni sistema de diseño documentado. Úsalo para consolidar patrones dispersos y reorganizar interfaces existentes dentro del alcance solicitado; deja una base para mantener con thump-content-composition. No es la ruta habitual para un cambio aislado ni para crear un producto desde cero.
metadata:
  version: "1.0.2"
---

# /thump-ui-homologation

Parte de una aplicación existente cuyo diseño puede estar disperso o sin documentar. Reconstruye lo implementado, resuelve inconsistencias y deja un sistema compartido aplicado a superficies reales. No necesita un prompt original, JSONC o captura de referencia. La falta de documentación no implica ausencia de identidad ni autoriza empezar de cero.

## Dos skills, una fuente

- **thump-ui-homologation:** intervención para comprender y ordenar un sistema existente; puede consolidar tokens, componentes, layouts, secciones y recorridos dentro del alcance autorizado.
- **thump-content-composition:** mantenimiento y extensión de la base resultante durante cambios posteriores. No ejecutes una homologación general por cada botón nuevo.
- **UI_GUIDE.md:** entrada común al estándar efectivo; los valores viven en el código. ARCHITECTURE gobierna responsabilidades y contratos técnicos. No crees una guía rival ni un catálogo duplicado.

La skill de consistencia existente también puede construir y consolidar UI: la distinción es el propósito y alcance de la intervención, no una prohibición técnica. No la modifiques para imponer esta división.

En proyectos nuevos o extensiones ordinarias, thump-architecture y thump-content-composition aplican las prácticas preventivas de límites, fuentes compartidas, consumidores y comprobación. No se necesita ejecutar esta skill como etapa posterior obligatoria. Al cerrar una intervención existente, respeta el contrato de seguimiento y cierre de thump-project-context y registra cambios relevantes con thump-release-notes dentro del alcance autorizado.

## Delimitar sin ampliar

Consulta instrucciones del proyecto, guías y seguimiento existentes. Identifica superficies y tareas incluidas. Una petición de auditoría entrega hallazgos; una petición de propuesta entrega una solución revisable; una petición de implementación debe llegar a código, consumidores y comprobaciones. No uses esta skill como autorización para implementar una propuesta.

Si se solicita homologar todo el sistema, inventaría todas sus superficies y trabaja por bloques hasta cubrirlas; un piloto no completa ese alcance. Si se pide un módulo, registra diferencias externas sin modificarlas por iniciativa propia.

Preserva funciones, datos, permisos, integraciones y contratos. No publiques, migres el stack, cambies identidad ni actives servicios de pago por invocar la skill. Reorganizar secciones o navegación requiere pertenecer al objetivo solicitado; conserva acceso a las funciones y compatibilidad de rutas/enlaces cuando corresponda. Una modificación de reglas de negocio exige alcance propio.

## 1. Reconstruir con evidencia

Inspecciona manifiestos y lockfiles, rutas, layouts, estilos globales y locales, temas, fuentes, iconos, componentes y consumidores. Identifica lenguajes, versiones y bibliotecas efectivas, incluyendo formularios, estado y movimiento cuando incidan en UX.

Distingue dependencia declarada, utilizada, heredada y candidata a retirar. No infieras que algo está aprobado porque aparece instalado. Consulta código y configuración antes de copiar una receta de otra versión.

Cuando sea viable, ejecuta la aplicación con su configuración existente e inspecciona recorridos reales. No actives operaciones externas con gasto o cambios reales sin autorización. Sin ejecución, documenta las inferencias del código y deja comportamiento y aspecto por validar.

Conserva una base proporcionada al cambio: estado de trabajo, diff y capturas o evidencia de los recorridos relevantes. No sobrescribas trabajo ajeno ni generes copias completas del repositorio por rutina.

## 2. Diagnosticar y elegir el estándar

Presenta un diagnóstico breve con rutas concretas:

`inconsistencia → evidencia → superficies/consumidores → solución → prioridad → comprobación`

Revisa jerarquía, navegación, secciones, terminología, tipografía, colores, densidad, componentes, estados, adaptación, temas y accesibilidad. Prioriza consecuencias sobre las tareas del usuario y el alcance compartido. Una diferencia deliberada entre usos no es necesariamente un defecto.

Elige patrones por utilidad, accesibilidad, cobertura de estados, adaptación, mantenimiento y costo de migración. El más frecuente no gana por defecto. Conserva identidad aprobada y registra contradicciones entre guía y código; no cambies el estándar silenciosamente para justificar una desviación.

Sin identidad documentada, infiere una base conservadora desde el conjunto y declara la inferencia. No importes marcas, colores, secciones ni bibliotecas de otros proyectos. Si varias alternativas incompatibles afectan materialmente al producto, formula una recomendación y solicita solo la decisión necesaria; continúa lo independiente. No repitas aprobaciones ya otorgadas.

## 3. Homologar código y experiencia

Antes de editar una fuente compartida, localiza sus consumidores, variantes, configuración y pruebas afectadas. Propón el orden de migración y comprueba un recorrido completo desde el primer bloque; aplica después el patrón al resto del alcance.

- **Tokens:** consolida colores semánticos, tipografía, espacio, densidad, tamaños, radios, bordes, elevación, capas y movimiento que el producto necesite. Usa el mecanismo instalado. Los literales pueden vivir en su definición central; evita repetición arbitraria en consumidores y documenta excepciones concretas.
- **Componentes:** reutiliza primero; unifica diferencias accidentales y conserva variantes funcionales. Mantén validación, errores, accesibilidad y APIs públicas cuando sea viable. No crees componentes gigantes ni un catálogo vacío. Retira duplicados solo tras migrar sus consumidores y comprobar referencias.
- **Bibliotecas y lenguajes:** conserva el stack. No conviertas todos los archivos de lenguaje por estética ni añadas dependencias competidoras. Justifica incorporaciones por una carencia real y verifica compatibilidad, licencia y costo antes de instalarlas. Nunca guardes claves en documentación o evidencias.
- **Secciones y layouts:** organiza según tareas reales, jerarquía y espacio disponible. Conserva contenido, accesos y funciones al reordenar. No conviertas todas las pantallas en la misma composición ni agregues módulos para completar una plantilla.
- **UX y contenido:** homologa nombres, ubicación de acciones equivalentes, formularios, validación, feedback y recuperación. Conserva entradas ante fallos recuperables; evita dobles envíos y controles que simulen éxito. Reutiliza el idioma y la internacionalización existentes.
- **Estados:** cubre selección, foco, deshabilitado, carga, vacío, error y éxito donde correspondan. Conserva el significado de estados semánticos y no dependas solo del color.
- **Adaptación:** comprueba anchos estrechos, poca altura, textos largos, zoom y teclado móvil. Adapta densidad por tarea. Resuelve desbordamientos dentro de la superficie que los necesita.
- **Temas y movimiento:** cubre los temas existentes; no añadas otro por rutina. Mantén foco y contraste en superficies flotantes y estados. Respeta movimiento reducido y evita efectos sin utilidad.

Si existe Impeccable y aporta al bloque, descubre y lee su skill: usa observación, auditoría y extracción según corresponda. No instales herramientas ni impongas una dirección estética por esa referencia. El proceso anterior funciona sin ella.

## 4. Comprobar antes de extender o cerrar

Ejecuta build, análisis estático y pruebas pertinentes disponibles. Para lógica o comportamiento no trivial, añade o adapta una comprobación pequeña que pruebe la consecuencia real, no la forma del código.

Inspecciona en navegador los recorridos modificados, su salida y recuperación, teclado/foco, estados, anchos y temas existentes. Contrasta antes/después y corrige regresiones materiales. Comprueba contraste, semántica, zoom al 200 % y movimiento reducido según el cambio; WCAG 2.2 AA es una referencia de evaluación, no un cumplimiento que se pueda afirmar sin evidencia suficiente.

Un build no acredita consistencia visual; una captura no acredita todo el comportamiento. Si falta entorno, navegador o credencial, separa implementación local, simulación y prueba real; marca lo no comprobado como **Por validar**. No retires una implementación necesaria mientras su reemplazo no esté comprobado en el alcance pertinente.

## 5. Dejar la base para mantenimiento

Crea o actualiza UI_GUIDE.md conservando las guías válidas: puede ser un índice hacia fuentes existentes. Documenta identidad y alcance, decisiones/inferencias, fuentes reales de tokens, componentes y variantes, patrones UX, excepciones, evidencia y pendientes. Enlaza código; no copies manualmente valores y versiones que ya tienen fuente operativa.

Antes de modificar una superficie, consulta **thump-content-composition** y resuelve el contrato de composición. Al preparar el traspaso, reutiliza esa misma revisión. Aplica sus reglas de documentación, referencias y comprobación al resultado existente, sin reiniciar el diagnóstico ni ampliar la intervención. Si falta, deja la guía utilizable e informa el límite; no finjas haber aplicado la skill ni la instales automáticamente.

Deja en AGENTS un enlace real a UI_GUIDE y una regla breve: consultar la guía y usar thump-content-composition para mantener o extender la UI; recurrir a thump-ui-homologation para una consolidación transversal solicitada. Conserva instrucciones y enlaces ajenos. Si AGENTS no existe, crea solo esa entrada mínima cuando se autorice implementar/documentar; no inicialices otros documentos por rutina.

Actualiza ARCHITECTURE solo si cambiaron estructura, responsabilidades o contratos técnicos. Mantén la actividad existente de seguimiento con cobertura y evidencia, sin borrar pendientes ni convertir propuestas en aprobaciones.

## Entrega y cierre

Informa qué se encontró, qué estándar se adoptó y con qué fundamento, qué se implementó, qué superficies se comprobaron y qué sigue pendiente. Incluye rutas reales a la guía y cambios principales.

El cierre depende del alcance: una auditoría concluye con evidencia y recomendaciones; una homologación implementada exige consumidores reales y verificación. No declares homologado todo el sistema por completar un piloto o redactar una guía. A partir de esa base, los cambios ordinarios continúan con thump-content-composition; los pendientes no se convierten automáticamente en estándares.
