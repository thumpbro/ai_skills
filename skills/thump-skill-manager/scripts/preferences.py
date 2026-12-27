"""Cambios acotados a la preferencia de redacción. La interfaz la opera el agente."""
import hashlib
import re

NAME = "thump-writing"
TARGETS = ("chatgpt", "claude")
HEADER = "Redacción predeterminada (thump-writing "
START = re.compile(r"(?m)^[ \t]*(?:\d+[.)][ \t]+)?(?P<block>Redacción predeterminada \(thump-writing [^\r\n]*)")
LEGACY = "Cuando te pida redactar, editar, resumir o mejorar un texto, aplica por defecto thump-writing "


def digest(text):
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def render(version, summary):
    if not isinstance(version, str) or not re.fullmatch(r"\d+\.\d+\.\d+(?:[-+][a-zA-Z0-9.+-]+)?", version):
        raise ValueError("Falta la versión válida de thump-writing.")
    if (not isinstance(summary, str) or not summary.strip() or summary.strip() != summary
            or len(summary.splitlines()) != 1 or HEADER in summary or "\0" in summary):
        raise ValueError("Proporciona un resumen en una sola línea.")
    return HEADER + version + "). " + summary


def replace(text, block, receipt, initial=None, limit=None):
    """No reconstruye el resto del campo. Falla si el bloque es ambiguo."""
    if not isinstance(text, str):
        raise ValueError("Falta el campo leído en la cuenta.")
    matches = list(START.finditer(text))
    if len(matches) > 1 or text.count(HEADER) > 1 or text.count(LEGACY) > 1:
        raise ValueError("Se detectaron varias reglas. Conserva el campo intacto.")
    if receipt and initial is not None:
        raise ValueError("La migración inicial ya se realizó.")
    if initial is not None:
        # Solo al migrar una redacción histórica reconocida por su huella previa.
        if (not isinstance(initial, dict) or not isinstance(initial.get("text"), str)
                or not initial["text"].startswith((HEADER, LEGACY))
                or digest(initial["text"]) != initial.get("sha256")
                or text.count(initial["text"]) != 1):
            raise ValueError("La preferencia inicial difiere de la versión conocida.")
        old = initial["text"]
        start = text.index(old)
        end = start + len(old)
        if (not re.fullmatch(r"[ \t]*(?:\d+[.)][ \t]+)?", text[:start].split("\n")[-1])
                or (text[end:] and not text[end:].startswith(("\n", "\r\n")))
                or NAME in (text[:start] + text[end:]).lower()):
            raise ValueError("No se pudo aislar la regla histórica.")
    else:
        if len(matches) != 1 or LEGACY in text:
            raise ValueError("Falta el bloque único de redacción. No se añadirá otro.")
        start, end = matches[0].span("block")
        old = text[start:end]
        if old != block and digest(old) != receipt.get("block_sha256"):
            raise ValueError("Cambió la regla en la cuenta. Conserva la edición manual.")
    result = text[:start] + block + text[end:]
    if limit is not None:
        if type(limit) is not int or limit <= 0 or len(result.encode("utf-16-le")) // 2 > limit:
            raise ValueError("El campo excede el límite. Acorta solo la regla de redacción.")
    return result


def operation(entry, target, source_hash, version, data, confirm=False):
    if entry["desired"] != "present" or target not in TARGETS or not isinstance(data, dict):
        raise ValueError("La sincronización requiere una fuente activa y un destino válido.")
    block = render(version, data.get("summary"))
    receipts = entry.get("instructions", {})
    current = receipts.get(target, {})
    before = data.get("before")
    expected = replace(before, block, current, data.get("initial"), data.get("limit"))
    # Para una misma entrega ambas cuentas deben recibir el mismo texto.
    for saved in receipts.values():
        if (saved.get("source_sha256") == source_hash and saved.get("generation") == entry["generation"]
                and saved.get("block_sha256") != digest(block)):
            raise ValueError("Usa el mismo resumen ya comprobado para esta entrega.")
    result = {"destination": target, "source_sha256": source_hash, "version": version,
              "generation": entry["generation"], "block_sha256": digest(block)}
    if confirm:
        if data.get("observed") != expected or data.get("outside_unchanged") is not True:
            raise ValueError("Falta comprobar el valor guardado y el resto de las preferencias.")
        return result
    return dict(result, changed=before != expected, block=block)


def audit(entry, source_hash):
    receipts = entry.get("instructions", {})
    states = {}
    for target in TARGETS:
        rec = receipts.get(target, {})
        ok = (bool(source_hash) and rec.get("source_sha256") == source_hash
              and rec.get("generation") == entry["generation"] and rec.get("destination") == target
              and rec.get("observed_at") and rec.get("block_sha256"))
        states[target] = {"pending": not ok, "observed_at": rec.get("observed_at"),
                          "version": rec.get("version")}
    if not any(state["pending"] for state in states.values()):
        if len({receipts[t]["block_sha256"] for t in TARGETS}) != 1:
            for state in states.values():
                state["pending"] = True
    return states
