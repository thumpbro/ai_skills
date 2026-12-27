# Aplicar Impeccable sin duplicar el sistema del proyecto

Consulta la versión disponible de Impeccable y sus referencias; no fijes rutas locales del autor del skill ni dependas de una versión de plugin concreta. Las referencias siguientes fueron contrastadas con Impeccable 4.3.1 al crear esta integración; sus nombres pueden cambiar.

| Necesidad | Capacidad a consultar | Uso dentro de esta skill |
| --- | --- | --- |
| Documentar UI existente | `reference/document.md`, scan mode | Extraer tokens, tipografía, componentes y disposición del código y la interfaz; no confundir reglas aprobadas con desviaciones observadas. |
| Consolidar repeticiones | `reference/extract.md` | Examinar consumidores, variantes y dependencias; extraer sólo dentro de una modificación autorizada. |
| Crear una base o superficie | `reference/new-work.md` y `reference/craft-floor.md` antes de editar UI | Respetar el brief, construir una solución efectiva, comprobar sus estados y documentar después lo implementado. |
| Evaluar calidad | `reference/audit.md`; `critique` cuando se requiera revisión UX | Verificar accesibilidad, jerarquía, responsive y uso real; registrar límites y evitar rondas de cambios sin evidencia. |

Sigue el setup vigente de Impeccable. Si el launcher de contexto falla, informa y consulta las fuentes del proyecto directamente según su fallback; no descargues ni instales utilidades adicionales sin alcance para ello. El contexto existente puede estar en UI_GUIDE, MASTER, DESIGN o fuentes equivalentes.

El usuario ha definido UI_GUIDE.md como entrada documental. Una preferencia de Impeccable por DESIGN.md no autoriza duplicar las guías ni crear PRODUCT.md, sidecars o hooks ajenos a la petición. Si una herramienta realmente necesita DESIGN.md o un sidecar, conserva un origen principal y deja clara la relación derivada; respeta el formato que esa herramienta consume. No cambies formatos de archivos existentes sin verificar consumidores.

Para extraer una guía no hace falta bautizar una metáfora visual ni reabrir decisiones de marca conocidas. La ausencia de un archivo concreto tampoco obliga a crear una identidad nueva. Si se pidió construir y la dirección ya está definida, continúa hasta una implementación y evidencia concretas; no termines en una semilla de diseño. Si sólo se pidió documentación, no construyas componentes adicionales.

Las referencias orientan el método, no aportan colores, fuentes ni componentes universales. Registra en UI_GUIDE las fuentes reales del proyecto y qué comprobaciones se realizaron. No declares uso de Impeccable cuando no se pudo acceder a él.
