# ai_skills

Colección personal de skills Thump para organizar proyectos, decisiones de arquitectura, interfaces, composición de contenido, entregas y continuidad entre sesiones.

## Colección

| Skill | Versión | Uso |
|---|---|---|
| [thump-architecture](skills/thump-architecture/SKILL.md) | 1.1.2 | Definir y mantener las decisiones de arquitectura. |
| [thump-content-composition](skills/thump-content-composition/SKILL.md) | 2.1.0 | Componer contenido y construir, documentar y verificar interfaces. |
| [thump-handoff](skills/thump-handoff/SKILL.md) | 1.1.1 | Preparar la continuidad del trabajo para otra sesión. |
| [thump-project-context](skills/thump-project-context/SKILL.md) | 2.4.0 | Iniciar o retomar un proyecto y registrar su estado. |
| [thump-release-notes](skills/thump-release-notes/SKILL.md) | 1.4.0 | Registrar cambios internos y preparar notas para usuarios. |
| [thump-skill-manager](skills/thump-skill-manager/SKILL.md) | 1.2.0 | Distribuir las skills y sincronizar las instrucciones de redacción en ChatGPT y Claude. |
| [thump-ui-homologation](skills/thump-ui-homologation/SKILL.md) | 1.0.2 | Consolidar interfaces de proyectos existentes. |
| [thump-writing](skills/thump-writing/SKILL.md) | 1.1.0 | Redactar y revisar textos con la voz del autor y mantener sus preferencias. |

## Contenido

Cada carpeta en `skills/` incluye `SKILL.md` y sus recursos: plantillas, referencias, scripts y metadatos de Codex cuando existen. `catalog.json` registra las versiones y las huellas de sus archivos. Las referencias que eran enlaces externos locales se incluyen como archivos regulares para que el repositorio pueda descargarse en otra máquina.

## Uso y continuidad

1. Consulta `thump-project-context` al iniciar o retomar un proyecto.
2. Aplica `thump-architecture` para las decisiones técnicas. Usa `thump-content-composition` para componer piezas y para crear o modificar interfaces desde la definición de reglas hasta la verificación visual.
3. Usa `thump-ui-homologation` cuando se solicite consolidar un proyecto existente.
4. Prepara las notas de cada entrega con `thump-release-notes` y conserva el contexto de continuidad con `thump-handoff`.

Configura `thump-writing` en las instrucciones personales de cada agente para aplicarla por defecto al redactar, editar o resumir textos. Composición y notas de versión integran esa revisión una sola vez. Para guardar un patrón nuevo en la colección, usa `thump-skill-manager`.

El flujo detallado está en [la guía práctica](skills/thump-project-context/references/flujo-practico.md). Al actualizar thump-writing, el gestor comprueba por separado su regla en las instrucciones de ChatGPT web y Claude. La instalación y distribución se documentan en [thump-skill-manager](skills/thump-skill-manager/SKILL.md).

## Portabilidad

Las skills aportan instrucciones y recursos; cada agente necesita sus propias herramientas, permisos e integraciones. Algunas instrucciones conservan rutas de la Mac de origen: deben resolverse en el equipo donde se usen. Claude Chat y Cowork requieren cargar su paquete personal; los cambios locales no se suben automáticamente a la cuenta.

Este repositorio guarda una versión de la colección. Su publicación no mueve las fuentes locales ni cambia los enlaces de las instalaciones existentes. Mantén una fuente editable por skill y actualiza los destinos que correspondan.
