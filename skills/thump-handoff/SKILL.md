---
name: thump-handoff
description: Prepara el traspaso de una tarea Thump a otra sesión o agente, con estado, evidencia y próximos pasos; enlaza las fuentes del proyecto sin duplicarlas. También se aplica al finalizar una entrega desde thump-release-notes. No implementa pendientes ni prepara el mensaje de arranque salvo que se solicite.
metadata:
  version: "1.1.1"
---

# /thump-handoff

## Leer la fuente única

Antes de ejecutar, lee [las instrucciones originales de handoff-doc](references/original.md) y aplícalas junto con esta integración Thump. La referencia es un enlace al original instalado, no una copia de sus instrucciones. Resuelve cualquier recurso relativo desde el directorio real de esa fuente. Si el enlace no resuelve, localiza la skill original en las fuentes del cliente; si no está disponible, informa la dependencia faltante sin fingir su ejecución ni instalarla automáticamente.

## Integración con el proyecto

Consulta AGENTS y la actividad pertinente de BACKLOG antes de preparar el traspaso. Reutiliza el cierre autorizado de thump-project-context sin volver a ejecutarlo ni editar sus documentos por rutina. Enlaza las secciones pertinentes de MEMORY, LESSONS, VALIDATION, ARCHITECTURE, UI_GUIDE y el historial cuando existan; identifica guías todavía pendientes y fuentes inaccesibles. No copies todos los documentos al handoff.

Distingue trabajo local, comprobado, desplegado y publicado; conserva cambios sin commit, bloqueos y siguiente acción sin convertirlos en permisos para otro agente. Aplica las condiciones de destino y privacidad de la fuente original. Si el usuario ya indicó un destino autorizado, no vuelvas a pedirlo. Un traspaso no requiere ejecutar todos los especialistas ni publicar nada.

## Invocación desde el cierre de un release

Cuando thump-release-notes te aplique al finalizar las notas definitivas de una entrega o cerrar su release, el handoff forma parte del alcance de ese cierre, salvo exclusión explícita del usuario. Identifica la entrega y reutiliza su handoff existente; no crees uno por cada edición de las notas ni cambies su fecha por consulta. Añade sólo hechos nuevos y conserva los antecedentes pertinentes.

Enlaza el registro y las notas disponibles junto con las fuentes que necesitará la siguiente sesión. Registra por separado implementación, validación, despliegue y publicación; un cierre documental no acredita producción. Un despliegue pendiente no impide un handoff honesto.

No vuelvas a invocar thump-release-notes ni reinicies thump-project-context para redactarlo: evita ciclos entre skills. Si falta un registro o no se puede comprobar una fuente, informa esa carencia sin fabricarlos. Usa el destino interno ya autorizado; si falta un destino imprescindible, solicita sólo esa ubicación conforme a la fuente original. No publiques el handoff por estar enlazado a una entrega.

Deja el traspaso con rutas comprobadas al Changelog, las notas de la entrega y las fuentes pertinentes cuando existan. La siguiente sesión usa directamente thump-project-context en modo Retomar para contrastar ese documento con el estado actual y separar lo hecho de lo pendiente. No requiere generar otro mensaje de arranque.
