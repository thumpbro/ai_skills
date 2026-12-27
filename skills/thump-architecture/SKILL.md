---
name: thump-architecture
description: Crea, construye y mantiene la arquitectura y principios técnicos de un proyecto, documentándolos en ARCHITECTURE.md con evidencia del código y decisiones. Úsalo para bases nuevas, cambios estructurales autorizados, consolidación de documentación o revisión de límites y contratos; no es una guía de estilo visual ni autoriza refactorizar al pedir sólo documentación.
metadata:
  version: "1.1.2"
---

# /thump-architecture

Relaciona decisiones técnicas con módulos, contratos y comportamiento comprobable. La arquitectura pertenece al proyecto: no impongas un stack, microservicios, capas, patrones o infraestructura por defecto. Cuando se solicite construir, entrega una base funcional o un cambio integrado con pruebas pertinentes, no sólo un diagrama futuro.

## Alcance y lectura

Lee AGENTS e instrucciones de subcarpetas, MEMORY, LESSONS, VALIDATION, BACKLOG y ARCHITECTURE existentes. Consulta UI_GUIDE si el cambio afecta interfaz, sin trasladar sus detalles aquí. Identifica repositorio, sistema y límites autorizados; no extiendas el trabajo a otros servicios por verlos en un diagrama.

- **Crear o cambiar arquitectura e implementar:** inspeccionar restricciones, tomar decisiones necesarias dentro del alcance, construir el cambio y comprobar consumidores antes de documentarlo como implementado.
- **Crear/actualizar sólo ARCHITECTURE:** inspeccionar código, configuración, pruebas y decisiones; cambiar sólo documentación. Si aún no hay código, distinguir arquitectura definida de implementación pendiente.
- **Auditar o proponer:** informar hallazgos y alternativas sin refactorizar ni editar archivos salvo que se solicite un informe.

La existencia de deuda no autoriza resolverla. Reutiliza decisiones explícitas; pregunta sólo por un punto imprescindible no inferible. Separa necesidades presentes de mejoras hipotéticas.

## Fuente única y conservación

ARCHITECTURE.md es la entrada estable del proyecto. Si existen mapas técnicos, estándares o ADR vigentes, enlázalos y delimita responsabilidades en lugar de crear copias. Conserva sus rutas y formatos cuando tengan consumidores. Un documento histórico no acredita el estado actual.

AGENTS sólo exige consultar esta guía antes de tocar estructura, contratos, dependencias, datos o principios técnicos. En una migración autorizada, guarda la base, traslada sus detalles aquí o a fuentes enlazadas y verifica el destino antes de sustituir el contenido por una referencia. No elimines reglas ni reescribas ADR aceptados como si acabaran de decidirse.

Usa [assets/ARCHITECTURE.md](assets/ARCHITECTURE.md) sólo para un archivo nuevo; en uno existente realiza cambios puntuales. Mantén separados **decisión aprobada**, **estructura implementada**, **verificación disponible** y **objetivo pendiente**. El código demuestra lo que existe, no lo que se aprobó; documenta cualquier contradicción y su actividad en BACKLOG.

## Base inicial creada por Project Context

thump-project-context puede haber creado ARCHITECTURE.md como base pendiente o índice de fuentes vigentes. Su existencia no acredita decisiones aprobadas ni contenido suficiente. Contrasta su estado con las fuentes reales y complétala mediante cambios localizados dentro del alcance; añade las secciones pertinentes de tu plantilla sin sustituir el documento ni perder referencias. Sólo cambia el estado de lo que realmente se haya definido, implementado o comprobado.

## Construir o consolidar con evidencia

1. **Descubrir lo pertinente.** Sigue un recorrido real desde la entrada hasta salida/almacenamiento. Inspecciona manifiestos, puntos de arranque, módulos, imports, contratos, configuración, errores y pruebas. Registra fuentes verificadas y dudas sin volcar secretos o datos personales.
2. **Definir límites.** Identifica responsabilidades, propiedad de datos, dependencias permitidas y compartidas. Distingue regla de negocio, adaptación/UI, servicios e infraestructura según la estructura real; no fuerces capas inexistentes ni ocultes un acoplamiento observado.
3. **Resolver la decisión actual.** Compara alternativas razonables sólo cuando hay una elección material. Considera compatibilidad, seguridad, operación, migración y reversibilidad pertinentes. No diseñes infraestructura para una demanda hipotética ni alteres criterios para favorecer el código existente.
4. **Implementar si está autorizado.** Cambia el mínimo alcance completo: interfaces, módulos y consumidores afectados. Conserva contratos o acompaña cambios incompatibles con versión/migración comprobable. Una petición de base nueva debe terminar en algo ejecutable dentro del alcance, no en carpetas vacías o pseudocódigo presentado como producto.
5. **Comprobar.** Ejecuta pruebas proporcionales de contratos y comportamiento, incluidos un caso negativo y consumidores compartidos cuando apliquen. Para tareas sólo documentales, verifica rutas, diagramas, decisiones, alcance y diff; no instales dependencias ni ejecutes suites de aplicación sin motivo adicional. Declara pruebas no ejecutadas y cobertura pendiente.
6. **Conectar la entrada.** Deja en AGENTS un enlace real a ARCHITECTURE y la instrucción de consultarlo antes de trabajar en estructura, contratos, datos, dependencias o principios técnicos. Conserva las instrucciones ajenas; si AGENTS no existe, crea una entrada mínima con esa referencia, sin copiar la arquitectura ni inventar otras reglas. No inicialices los demás documentos por rutina. Comprueba el enlace como parte de la entrega.
7. **Actualizar guía y seguimiento.** Describe el resultado real y enlaza evidencia. En BACKLOG conserva ID, alcance/entorno, criterio, estado y antecedentes; implementado sin validación queda por validar. Una decisión aprobada no significa implementada, y una implementación local no implica publicación. No recrees el resto de documentos ni cambies servicios externos como efecto lateral.

## Base técnica de UI desde el inicio

Cuando el alcance incluya frontend, define y construye las responsabilidades de rutas, layouts, componentes compartidos, estado y acceso a datos que el recorrido actual necesite. Inspecciona consumidores antes de modificar contratos compartidos. Evita duplicar lógica de negocio o crear una jerarquía de capas para usos futuros.

Coordina con thump-content-composition: ARCHITECTURE conserva responsabilidades y dependencias; UI_GUIDE conserva tokens, variantes y patrones de interacción. Reutiliza las decisiones y fuentes de cada una sin copiarlas. Comprueba un recorrido integrado y su recuperación ante fallos pertinentes antes de declarar funcional la base.

Estas prácticas se aplican al construir, sin esperar una homologación posterior ni ejecutar thump-ui-homologation como paso obligatorio. Esa skill queda para ordenar interfaces existentes dentro de una intervención solicitada. El diseño inicial reduce desviaciones, pero no acredita ausencia de deuda ni reemplaza la verificación.

## Coordinación y cierre

Retoma la actividad y reglas con el contrato de thump-project-context sin volver a inicializar sus documentos. Al cerrar, actualiza ARCHITECTURE y la actividad afectada; registra cambios relevantes con thump-release-notes dentro del alcance autorizado. Si se necesita un traspaso, enlaza decisiones, contratos, evidencia y pendientes en el handoff. No publiques ni generes documentos vacíos por completar una secuencia.

## Contenido útil de ARCHITECTURE

- **Contexto y mapa:** propósito, límites del sistema, stack observado y fuente de sus versiones; módulos y puntos de entrada con rutas.
- **Responsabilidades y dependencias:** qué pertenece a cada módulo, direcciones permitidas, código compartido y límites entre dominios.
- **Flujo y estado:** entrada/salida, identidad de entidades, persistencia, caché, fuentes principales, recuperación y caducidad cuando existan. Un diagrama debe corresponder a código observado o estar marcado como objetivo.
- **Contratos:** esquemas, API/eventos, validación en fronteras, compatibilidad y versionado aplicables; enlazar contratos existentes sin copiar todo el esquema.
- **Principios técnicos verificables:** cada principio incluye alcance, razón, fuente y forma de comprobarlo. Evitar consignas como SOLID o escalabilidad sin explicar qué decisión concreta condicionan. No convertir una anomalía implementada en política aprobada.
- **Operación y límites:** configuración, secretos sólo por nombre, errores, reintentos, observabilidad, pruebas y despliegue según lo que el proyecto realmente necesita. Diferenciar probado, supuesto y no comprobado.
- **Decisiones y deuda:** ADR pertinentes, desviaciones conocidas y actividades enlazadas a BACKLOG. La guía mantiene el mapa vigente, no una cronología completa ni otra copia del tablero.

## Decisiones arquitectónicas y apoyo Han

Descubre las capacidades Han disponibles cuando aporten al alcance: `code-overview` o `investigate` para evidencia focalizada, `architectural-analysis` para una revisión estructural solicitada o de riesgo material, `architectural-decision-record` para una decisión significativa. Lee la skill concreta antes de usarla. No actives una auditoría amplia ni un equipo de agentes por una actualización documental pequeña. Si Han no está disponible, sigue el proceso anterior y declara ese límite sin bloquear el trabajo posible.

Crea o actualiza un ADR cuando exista una decisión con consecuencias relevantes, no por cada archivo. Conserva el formato del proyecto. Incluye contexto y necesidad actual, decisión, alternativas reales, consecuencias, estado, fecha y referencias; no inventes aprobaciones ni alternativas consideradas. Una propuesta queda propuesta; sólo una decisión aprobada se marca aceptada. Al sustituirla, conserva el antecedente y enlaza la sucesora. Un ADR registra el porqué; ARCHITECTURE describe cómo queda el sistema.

## Entrega

Informa arquitectura documentada, código cambiado si se autorizó, decisiones y evidencia. Verifica enlaces, compatibilidad declarada, consumidores y conservación de instrucciones anteriores. Identifica lo implementado y lo pendiente sin confundir prueba, CI y despliegue. Esta skill no publica, cambia infraestructura externa ni migra datos sin autorización aplicable.
