# Arquitectura de {{PROJECT_NAME}}

Propósito: describir la construcción técnica vigente y los principios que deben respetarse.
Alcance: {{SCOPE}}.
Última actualización relevante: {{DATE}}.

## Fuentes y estado

Identificar código, configuración, contratos, pruebas y decisiones revisados. Separar aprobado, implementado, comprobado y pendiente. Enlazar mapas/ADR existentes; no reemplazar documentos históricos por conjetura.

## Contexto y módulos

| Módulo / límite | Responsabilidad | Entrada / ubicación | Dependencias pertinentes | Estado |
| --- | --- | --- | --- | --- |

Añadir un diagrama sólo si aclara un flujo real o una decisión; señalar expresamente cualquier parte propuesta.

## Flujo de datos y contratos

Documentar el recorrido pertinente de entrada a salida, propiedad de datos, validaciones, contratos y compatibilidad. Enlazar esquemas o APIs existentes. No asumir servicios o almacenamiento que no estén presentes.

## Principios técnicos

| Principio / alcance | Razón y fuente de decisión | Aplicación observada | Comprobación / brecha |
| --- | --- | --- | --- |

Los principios deben condicionar decisiones concretas. No declarar un patrón obligatorio sin evidencia o decisión aprobada.

## Estado, operación y recuperación

Registrar persistencia/caché y sus límites, configuración, errores, recuperación, observabilidad y operación cuando apliquen. Referenciar nombres de variables sin valores secretos. Diferenciar pruebas locales, CI y publicación.

## Decisiones y pendientes

Enlazar ADR pertinentes y actividades del BACKLOG; conservar fuentes anteriores y explicar qué sustituye una decisión nueva. No presentar un objetivo como arquitectura implementada.

## Validación y mantenimiento

Vincular pruebas/criterios existentes y los límites de la evidencia. Actualizar al cambiar límites, contratos o principios. AGENTS dirige a esta guía; UI_GUIDE mantiene detalles visuales. Las actividades siguen en BACKLOG y las reglas de negocio en MEMORY.
