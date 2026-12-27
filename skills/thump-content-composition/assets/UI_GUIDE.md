# Guía de UI de {{PROJECT_NAME}}

Propósito: construir y mantener interfaces coherentes con el sistema de este proyecto.
Alcance: {{SCOPE}}.
Última actualización relevante: {{DATE}}.

## Fuentes y estado

Identificar instrucciones, guías previas, tokens/temas, componentes y referencias visuales efectivamente inspeccionados. Conservar una fuente principal por decisión; si existe MASTER o DESIGN, enlazarlo con su responsabilidad, sin copiar todo su contenido.

Distinguir decisión aprobada, implementación observada, comprobación y pendiente. Esta estructura no acredita que una interfaz esté construida ni autoriza rediseñarla.

## Identidad y criterios de uso

Documentar propósito, usuarios, restricciones y decisiones de identidad sustentadas. Las decisiones desconocidas se señalan como pendientes, no como estándares.

## Bibliotecas y recursos

| Recurso | Propósito | Uso observado / aprobación | Fuente de versión o configuración | Condiciones / pendientes |
| --- | --- | --- | --- | --- |

## Tokens y composición

Registrar colores por función, tipografía, espaciado, densidad, tamaños, radios, sombras y movimiento que existan o se hayan definido dentro del alcance. Para cada decisión: token, función, fuente y estado. Reutilizar la escala vigente. Si falta una medida necesaria, definirla antes de implementar y enlazar su fuente compartida.

### Jerarquía de texto

| Función y nivel semántico | Cuándo aporta información | Estilo reutilizable | Separación del contenido |
| --- | --- | --- | --- |

Cubrir título de pantalla, sección, subsección, subtítulo opcional y ayuda. Omitir las repeticiones y el espacio de los elementos ausentes.

### Secciones, grupos y espaciados

Delimitar las secciones según la tarea. Identificar qué elementos forman un grupo y quién controla cada distancia para que los espacios no se sumen por accidente.

| Función | Token o estilo y fuente | Valor o referencia | Adaptación por ancho | Responsable y ejemplo |
| --- | --- | --- | --- | --- |
| Padding de página por eje | | | | |
| Padding de contenedor por eje | | | | |
| Título y contenido | | | | |
| Dentro de un grupo | | | | |
| Entre grupos | | | | |
| Entre secciones | | | | |

Completar las filas aplicables antes de crear o modificar el elemento. Usar referencias a los valores efectivos. Verificar las distancias renderizadas y las pantallas equivalentes dentro del alcance.

## Componentes y ejemplos

| Componente | Ruta principal | Variantes y estados | Consumidor / ejemplo | Comprobación |
| --- | --- | --- | --- | --- |

Incluir ejemplos reales mínimos de uso cuando existan. No presentar componentes propuestos como disponibles.

## Patrones de interacción y adaptación

Documentar los patrones pertinentes de navegación, captura, avisos, carga, vacío, error y guardado; disposición según ancho, teclado/foco, zoom y movimiento reducido. Enlazar reglas funcionales en lugar de duplicarlas.

## Excepciones y comprobaciones

Registrar alcance, motivo y evidencia de excepciones; enlazar su actividad de BACKLOG cuando exista. Separar pruebas realizadas de las pendientes. La documentación visual no acredita por sí sola recorridos ni accesibilidad completa.

## Mantenimiento

Actualizar al incorporar o cambiar un patrón compartido. AGENTS sólo dirige a esta guía antes de trabajar en UI. Los límites técnicos pertenecen a ARCHITECTURE; las actividades a BACKLOG. Comprobar enlaces y consumidores antes de retirar referencias antiguas.
