---
name: thump-skill-manager
description: Instala, actualiza, verifica o retira una skill en los agentes de Saúl. Úsala para distribuir una skill, resolver una versión vieja, comprobar el selector de ChatGPT o Codex, mantener los enlaces de Claude Code, Antigravity y Cursor, y actualizar o retirar la copia privada de Claude para Mac y Cowork.
metadata:
  version: "1.0.1"
---

# /thump-skill-manager

Gestiona una sola fuente editable por skill. Mantén sus enlaces en la Mac y su copia privada en Claude. Completa la operación en ambos lados antes de darla por terminada. Trabaja sobre los nombres pedidos. Una solicitud sobre la familia Thump incluye solo nombres propios con el prefijo `thump-`.

## Identificar el alcance

1. Confirma el equipo, el proyecto si corresponde, el nombre del frontmatter, la fuente canónica y la intención (alta, actualización, baja o auditoría). Resuelve los enlaces existentes antes de elegir la fuente. En la Mac de Saúl, los Thump anteriores tienen su fuente en `~/.codex/skills`. Los más recientes viven en `~/Desktop/MCBrokers/Skills`.
2. Trata ChatGPT para Mac (selector **Local file**) y Codex como consumidores del catálogo local. Comprueba Claude Code también desde fuera del proyecto. Revisa los perfiles actual y anterior de Antigravity y el perfil de Cursor si existe. Cuando se conozcan enlaces exclusivos de un proyecto, pasa su raíz con `--project`. Registra aparte la cuenta de Claude abierta en la app, que también utiliza Cowork.
3. Usa los scripts distribuidos junto a este archivo con Python 3.9 o posterior. Ejecuta las operaciones locales en la Mac que aloja las fuentes. Si la sesión está en una máquina remota o la carpeta de destino está protegida, conserva el trabajo verificable, entrega la instrucción exacta para esa Mac y vuelve a comprobar el resultado tras su ejecución.

## Alta o actualización

Desde la carpeta de esta skill, sustituye `NOMBRE` y `FUENTE` por el nombre real y la ruta absoluta al directorio canónico. Usa comillas para las rutas con espacios.

```sh
python3 scripts/manage.py plan NOMBRE --source "FUENTE" --for install
python3 scripts/registry.py track NOMBRE --source "FUENTE"
python3 scripts/manage.py install NOMBRE --source "FUENTE"
python3 scripts/manage.py status NOMBRE --source "FUENTE"
```

Para actualizar, edita la fuente canónica autorizada, actualiza su versión cuando la skill lleve versión y usa `--for update` y `update`. Los enlaces transmiten las modificaciones locales. Si una copia tiene el mismo nombre y contenido independiente, compara los archivos y conserva ambas versiones hasta resolver la diferencia. Para adoptar una copia física idéntica usa `--adopt-identical`; la operación conserva un respaldo. Comprueba también los recursos que la skill cita, como plantillas, imágenes y scripts. Una modificación en un recurso puede requerir una nueva carga aunque el nombre o la versión de SKILL.md sigan iguales.

### Copia privada de Claude para Mac y Cowork

1. Prepara el paquete en un directorio temporal vacío con `python3 scripts/package_claude.py --source "FUENTE" --output-dir "DIRECTORIO"`. Conserva la huella `sha256` que devuelve. `--fingerprint` permite calcularla sin generar el ZIP. Revisa cualquier dependencia que el empaquetador marque.
2. Abre **Claude → Plugins** y localiza el nombre exacto en los elementos del usuario. En versiones que muestren **Customize → Skills**, usa la sección de skills personales. Para una alta usa **Add → Upload plugin**, que también admite paquetes de skills. Comprueba el nombre y la descripción en la vista previa. Elige el alcance privado.
3. Para actualizar en Claude Mac, genera el archivo completo con `package_claude.py --source "FUENTE" --output-dir "DIRECTORIO" --format skill`. Abre la ficha existente y usa **More options → Upload new version**. Este diálogo exige la extensión `.skill` para conservar todos los recursos; subir únicamente SKILL.md reemplaza también los archivos auxiliares. Si otra versión del cliente usa un flujo de carga, sube el paquete y confirma el reemplazo del elemento correspondiente. Actualiza una por vez. Si la interfaz propone crear un duplicado, detente y comprueba el elemento ya existente. Mantén la versión anterior disponible hasta confirmar el reemplazo.
4. Abre el detalle después de la operación. Comprueba **Added** o estado activo, privacidad, nombre exacto y los archivos de esta versión. Cuando la interfaz permita descargar, compara los contenidos portables contra la fuente. Si la evidencia es visual, registra qué viste, la versión interna o un cambio distintivo y su URL personal. El número de versión que Claude asigna al contenedor puede diferir del de la skill. Un botón de carga exitoso por sí solo es evidencia insuficiente.
5. Registra lo comprobado y audita. Usa la URL real del elemento, la huella del paquete efectivamente cargado y una nota concreta. Para una verificación por exportación, calcula la huella portable de los archivos descargados y usa `--evidence export --export-sha256 HUELLA_EXPORTADA`. Mantén los paquetes y el registro fuera de las fuentes.

```sh
python3 scripts/registry.py confirm NOMBRE --sha256 HUELLA --url "URL_DE_CLAUDE" --evidence ui --note "Detalle privado y contenido de la versión comprobados"
python3 scripts/registry.py audit NOMBRE
```

## Baja en todos los destinos

1. Una petición explícita de retirar una skill identifica el nombre y alcance. Si el usuario pide solo desactivarla, usa esa operación y conserva la distinción. La desaparición accidental de una carpeta se trata como incidencia hasta conocer la intención del usuario.
2. Ejecuta `manage.py plan NOMBRE --source "FUENTE" --for remove`. Si la fuente vive directamente en un catálogo activo, añade `--archive-source` al plan y a la baja para conservar un respaldo fuera del catálogo. Verifica que exista una copia recuperable de los contenidos que retirarás de Claude. Si el elemento estaba compartido o hay versiones discrepantes, resuelve el alcance antes de intervenir.
3. Para una baja solicitada, ejecuta `registry.py retire NOMBRE` y después `manage.py remove NOMBRE --source "FUENTE" --confirm NOMBRE` con los modificadores del plan. Conserva el respaldo. Comprueba el retiro con `manage.py status NOMBRE --source "FUENTE" --expect absent`, incluidos los enlaces exclusivos de los proyectos registrados.
4. En Claude Mac, el menú de la ficha ofrece **Download**, **Disable** y **Delete**. Usa **Download** si falta el respaldo. Usa **Delete** únicamente cuando el usuario haya pedido la baja total de esa copia personal. Para una pausa, usa **Disable**. Comprueba que el catálogo deja de mostrarla como agregada y que su comando ya no está disponible. Desactivar deja el elemento en la cuenta; para una baja total, verifica el resultado correspondiente. Las cachés sincronizadas de Claude Code las gestiona el cliente.
5. Ejecuta `registry.py confirm-removed NOMBRE --evidence ui --note "Resultado comprobado en la cuenta"` y `registry.py audit NOMBRE`. Conserva el registro de baja para detectar si quedó una copia activa. Si se retira este mismo gestor, conserva una copia de trabajo fuera de las carpetas activas hasta terminar la verificación.

## Auditoría y evidencia

Haz esta revisión cuando Saúl ejecute el gestor. Revisa también las ediciones directas de Finder que ocurrieron desde la última verificación. Ejecuta `python3 scripts/registry.py audit` para revisar todo el inventario, o pasa un nombre para limitarlo. Para otra herramienta usa `audit --json`. En la Mac de Saúl el registro se guarda en `~/Desktop/MCBrokers/Skills/Estado/distribucion.json`. Se conserva fuera de los paquetes personales. Un resultado pendiente incluye los destinos que aún requieren atención. Su salida compara el contenido actual con la última operación verificada en Claude. Vuelve a abrir el catálogo remoto para una comprobación en vivo. Si falta la fuente, distingue una baja registrada de un archivo movido o de un equipo desconectado. Reintenta solo los destinos pendientes. Una instalación parcial puede completarse en otro turno.

Informa por plataforma si quedó visible en su catálogo, si únicamente comprobaste sus archivos, cuándo verificaste la copia de cuenta y qué destino falta. Cuando sea posible, usa el listado real de skills de la app ChatGPT y del CLI Codex. En Claude Code usa su listado de comandos desde una carpeta vacía. Si Cursor tiene solo un perfil instalado, informa que la prueba de interfaz queda pendiente. Una copia de Claude confirmada en la cuenta personal cubre Chat y Cowork en esa cuenta.
