---
name: thump-skill-manager
description: Mantiene una fuente editable por skill y verifica sus destinos. Aplícala al crear o modificar archivos de cualquier skill thump-* para actualizar también thumpbro/ai_skills y su ficha privada de Claude. Úsala asimismo para instalar, auditar o retirar skills en los agentes de Saúl.
metadata:
  version: "1.1.1"
---

# /thump-skill-manager

Gestiona una sola fuente editable por skill. Para la familia `thump-*`, mantén sus enlaces en la Mac, la versión en **`thumpbro/ai_skills`, rama `main`**, y la ficha privada de Claude. Una modificación termina cuando los tres destinos están comprobados. Trabaja sobre las skills afectadas; una petición sobre toda la familia incluye los nombres propios con el prefijo `thump-`.

## Aplicación al modificar Thump

Si el encargo modifica `SKILL.md`, una plantilla, referencia, script o metadato dentro de una fuente Thump, aplica este cierre como parte del trabajo, aunque Saúl no vuelva a nombrar al gestor. La autorización vigente cubre actualizar esos cambios en el GitHub personal indicado y en Claude. Conserva las demás skills y las fichas existentes. Una modificación de un proyecto que simplemente usa Thump no modifica la colección.

La fuente local es la editable. Los perfiles usan enlaces; GitHub y Claude reciben entregas de esa fuente. Los archivos preparados por el gestor son instantáneas de solo lectura fuera de las fuentes, nunca nuevas instalaciones ni lugares de edición. No conviertas un checkout de GitHub, una descarga de Claude o un paquete temporal en otra fuente activa.

El cierre lo ejecuta el agente dentro del encargo. No se instala un observador permanente del sistema de archivos. Una edición manual de Finder queda pendiente hasta la siguiente auditoría y entrega.

## Identificar el alcance

1. Identifica el equipo, el proyecto si corresponde, el nombre del frontmatter, la fuente canónica y la intención (alta, actualización, baja o auditoría). Resuelve los enlaces existentes antes de elegir la fuente. Comprueba el registro y las rutas físicas. Si una ubicación antigua ya no existe, revisa la carpeta vigente de herramientas de IA y sus enlaces antes de asumir que falta la fuente. Una carpeta con nombre descriptivo es válida cuando el enlace hermano con el nombre exacto del frontmatter resuelve a ella. Contrasta la ubicación con el historial y las huellas previas antes de reparar enlaces o actualizar el registro. Si la fuente no se puede identificar, conserva lo preparado y registra el bloqueo.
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

Si conoces la ubicación anterior de una fuente movida, pasa `--previous-source "RUTA_ANTERIOR"` al plan y a la actualización. Solo permite reparar enlaces rotos que resuelvan a esa ubicación y correspondan a la misma skill; conserva los enlaces ajenos o el contenido independiente. `status` sigue verificando que todos resuelvan al mismo original.

### Preparar una entrega Thump

Después de probar el cambio, prepara ambos destinos desde la misma fuente. Descarga primero `main` del repositorio personal en un repositorio Git de trabajo; puede ser bare para evitar otra copia editable. Usa credenciales de `thumpbro`, sin cambiar la cuenta o configuración global del trabajo.

```sh
git --git-dir="GIT_DIR" fetch origin main:refs/remotes/origin/main
git --git-dir="GIT_DIR" rev-parse refs/remotes/origin/main
python3 scripts/distribution.py prepare --source "FUENTE" --output-dir "DIRECTORIO_VACIO" --git-dir "GIT_DIR" --commit SHA_MAIN
```

`delivery.json` contiene las huellas y el alcance. `github/skills/NOMBRE/` incluye los recursos y `agents/openai.yaml`; el paquete `.skill` omite únicamente ese metadato exclusivo de Codex. Se incluyen los contenidos de referencias enlazadas permitidas, no enlaces absolutos que fallarían en otra máquina. El preparador comprueba nombres, recursos y posibles credenciales con las reglas del empaquetador existente.

### Actualizar el GitHub personal

1. Usa exclusivamente **`https://github.com/thumpbro/ai_skills`**, rama **`main`**. El repositorio es público. Conserva fuera de él los registros de distribución, URLs privadas de Claude, credenciales y archivos ajenos a las skills. No uses la conexión laboral por su nombre de sesión: comprueba propietario, cuenta y permiso efectivo de escritura.
2. Publica la instantánea preparada en `skills/NOMBRE/`, junto con su entrada actualizada de `catalog.json` y la fila de versión del README cuando el preparador la reconozca. Los demás elementos del catálogo se conservan. Revisa `obsolete_github_paths`: retira solo los recursos obsoletos de esa skill que corresponden a la modificación autorizada. No borres por inferencia otras carpetas ni versiones.
3. Usa Git o el conector si la autenticación personal lo permite; si solo está disponible la sesión web personal, usa su interfaz. Conserva la rama y los cambios remotos actuales. No fuerces el historial. Si otra persona o sesión cambió los mismos archivos desde la preparación, compara antes de continuar.
4. Descarga el nuevo `main` y verifica el SHA completo que quedó publicado. Este comando compara todos los archivos, sus permisos y la entrada del catálogo; detecta recursos omitidos o sobrantes. Guarda el comprobante con la huella **completa de GitHub**, que también incluye `openai.yaml`.

```sh
git --git-dir="GIT_DIR" fetch origin main:refs/remotes/origin/main
python3 scripts/distribution.py verify-github --source "FUENTE" --git-dir "GIT_DIR" --commit SHA_PUBLICADO
python3 scripts/registry.py confirm-github NOMBRE --git-dir "GIT_DIR" --commit SHA_PUBLICADO --sha256 HUELLA_GITHUB
```

Los scripts preparan y verifican; la publicación la hace el agente mediante la herramienta autenticada disponible. No contienen tokens ni intentan fabricar una integración de Claude. Si faltan sesión o permisos, conserva el paquete y el estado pendiente del destino afectado. Reanuda ese destino cuando se resuelva el acceso y vuelve a comprobar el resultado antes de repetir una carga.

### Copia privada de Claude para Mac y Cowork

1. Para Thump, usa el `.skill` y la huella **`claude_sha256`** de la entrega anterior. Para otras skills conserva `python3 scripts/package_claude.py --source "FUENTE" --output-dir "DIRECTORIO"`. `--fingerprint` permite calcular la huella portable sin generar el ZIP. Revisa las dependencias que el empaquetador marque.
2. Abre **Claude → Plugins** y localiza el nombre exacto en los elementos del usuario. En versiones que muestren **Customize → Skills**, usa la sección de skills personales. Para una alta usa **Add → Upload plugin**, que también admite paquetes de skills. Comprueba el nombre y la descripción en la vista previa. Elige el alcance privado.
3. Para actualizar en Claude Mac, genera el archivo completo con `package_claude.py --source "FUENTE" --output-dir "DIRECTORIO" --format skill`. Abre la ficha existente y usa **More options → Upload new version**. Este diálogo exige la extensión `.skill` para conservar todos los recursos; subir únicamente SKILL.md reemplaza también los archivos auxiliares. Si otra versión del cliente usa un flujo de carga, sube el paquete y confirma el reemplazo del elemento correspondiente. Actualiza una por vez. Si la interfaz propone crear un duplicado, detente y comprueba el elemento ya existente. Mantén la versión anterior disponible hasta confirmar el reemplazo.
4. Abre el detalle después de la operación. Comprueba **Added** o estado activo, privacidad, nombre exacto y los archivos de esta versión. Cuando la interfaz permita descargar, compara los contenidos portables contra la fuente. Si la evidencia es visual, registra qué viste, la versión interna o un cambio distintivo y su URL personal. El número de versión que Claude asigna al contenedor puede diferir del de la skill. Un botón de carga exitoso por sí solo es evidencia insuficiente.
5. Registra lo comprobado y audita. Usa la URL real del elemento, la huella del paquete efectivamente cargado y una nota concreta. Para una verificación por exportación, calcula la huella portable de los archivos descargados y usa `--evidence export --export-sha256 HUELLA_EXPORTADA`. Mantén los paquetes y el registro fuera de las fuentes.

```sh
python3 scripts/registry.py confirm NOMBRE --sha256 HUELLA --url "URL_DE_CLAUDE" --evidence ui --note "Detalle privado y contenido de la versión comprobados"
python3 scripts/registry.py audit NOMBRE
```

### Cierre de una modificación

Haz una última auditoría después de descargar `main`:

```sh
python3 scripts/registry.py audit NOMBRE --git-dir "GIT_DIR" --json
```

Un resultado `pending: false` exige enlaces válidos, una copia de Claude cotejada con la fuente actual y GitHub coincidente. Los comprobantes son independientes: una carga correcta en Claude no confirma GitHub ni a la inversa. Una edición posterior cambia la huella del destino correspondiente y vuelve a marcarlo pendiente. Si hubo una entrega parcial, conserva el comprobante válido y reintenta solo lo pendiente. No cierres con «sincronizado» mientras falte un destino.

## Baja en todos los destinos

1. Una petición explícita de retirar una skill identifica el nombre y alcance. Si el usuario pide solo desactivarla, usa esa operación y conserva la distinción. La desaparición accidental de una carpeta se trata como incidencia hasta conocer la intención del usuario.
2. Ejecuta `manage.py plan NOMBRE --source "FUENTE" --for remove`. Si la fuente vive directamente en un catálogo activo, añade `--archive-source` al plan y a la baja para conservar un respaldo fuera del catálogo. Verifica que exista una copia recuperable de los contenidos que retirarás de Claude. Si el elemento estaba compartido o hay versiones discrepantes, resuelve el alcance antes de intervenir.
3. Para una baja solicitada, ejecuta `registry.py retire NOMBRE` y después `manage.py remove NOMBRE --source "FUENTE" --confirm NOMBRE` con los modificadores del plan. Conserva el respaldo. Comprueba el retiro con `manage.py status NOMBRE --source "FUENTE" --expect absent`, incluidos los enlaces exclusivos de los proyectos registrados.
4. En Claude Mac, el menú de la ficha ofrece **Download**, **Disable** y **Delete**. Usa **Download** si falta el respaldo. Usa **Delete** únicamente cuando el usuario haya pedido la baja total de esa copia personal. Para una pausa, usa **Disable**. Comprueba que el catálogo deja de mostrarla como agregada y que su comando ya no está disponible. Desactivar deja el elemento en la cuenta; para una baja total, verifica el resultado correspondiente. Las cachés sincronizadas de Claude Code las gestiona el cliente.
5. Ejecuta `registry.py confirm-removed NOMBRE --evidence ui --note "Resultado comprobado en la cuenta"` y `registry.py audit NOMBRE`. Conserva el registro de baja para detectar si quedó una copia activa. Si se retira este mismo gestor, conserva una copia de trabajo fuera de las carpetas activas hasta terminar la verificación.

Para una baja total solicitada de una Thump, retira también su carpeta y entrada de catálogo en el GitHub personal mediante un commit recuperable. Después de descargar `main`, usa `registry.py confirm-github-removed NOMBRE --git-dir "GIT_DIR" --commit SHA_PUBLICADO`. La desaparición accidental de una fuente no autoriza a retirar sus copias.

## Auditoría y evidencia

Haz esta revisión cuando Saúl ejecute el gestor. Incluye las ediciones directas de Finder desde la última verificación. Ejecuta `python3 scripts/registry.py audit` para revisar el inventario, o pasa un nombre para limitarlo. `--json` distingue `claude_pending`, `github_pending` y los perfiles locales. El registro se resuelve junto a la fuente real en `Skills/Estado/distribucion.json`; `--registry` o `THUMP_SKILL_REGISTRY` permiten elegirlo expresamente. En otros equipos usa el almacenamiento personal de Thump. El registro queda fuera de los paquetes y de GitHub.

Sin `--git-dir`, la auditoría compara las huellas actuales con los últimos comprobantes guardados; informa su fecha y no afirma haber consultado GitHub en vivo. Para comprobar el contenido remoto, descarga primero `main` y pasa `--git-dir`. Vuelve a abrir el catálogo de Claude para una comprobación en vivo. Si falta la fuente, distingue una baja registrada de un archivo movido o de un equipo desconectado. Conserva y comunica los pendientes.

Informa por plataforma si quedó visible en su catálogo, si únicamente comprobaste sus archivos, cuándo verificaste la copia de cuenta y qué destino falta. Cuando sea posible, usa el listado real de skills de la app ChatGPT y del CLI Codex. En Claude Code usa su listado de comandos desde una carpeta vacía. Si Cursor tiene solo un perfil instalado, informa que la prueba de interfaz queda pendiente. Una copia de Claude confirmada en la cuenta personal cubre Chat y Cowork en esa cuenta.
