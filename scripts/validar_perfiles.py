#!/usr/bin/env python3
"""Valida los perfiles de controles de perfiles/*.json.

Comprueba:
  - que cada perfil cumple perfiles/esquema.json,
  - que no hay ids de elemento repetidos dentro de un perfil,
  - que no hay ids de perfil repetidos,
  - que las acciones de tipo "perfil" apuntan a un perfil que existe.

Uso: python3 scripts/validar_perfiles.py
Requiere: pip install jsonschema
"""
import json
import sys
from pathlib import Path

try:
    from jsonschema import Draft202012Validator
except ImportError:
    sys.exit("Falta jsonschema: pip install jsonschema")

RAIZ = Path(__file__).resolve().parent.parent
CARPETA = RAIZ / "perfiles"


def main() -> int:
    esquema = json.loads((CARPETA / "esquema.json").read_text(encoding="utf-8"))
    Draft202012Validator.check_schema(esquema)
    validador = Draft202012Validator(esquema)

    errores: list[str] = []
    perfiles: dict[str, dict] = {}

    for ruta in sorted(CARPETA.glob("*.json")):
        if ruta.name == "esquema.json":
            continue
        try:
            datos = json.loads(ruta.read_text(encoding="utf-8"))
        except json.JSONDecodeError as e:
            errores.append(f"{ruta.name}: JSON no válido: {e}")
            continue

        for err in validador.iter_errors(datos):
            camino = "/".join(str(p) for p in err.absolute_path) or "(raíz)"
            errores.append(f"{ruta.name}: {camino}: {err.message}")

        pid = datos.get("id")
        if pid in perfiles:
            errores.append(f"{ruta.name}: id de perfil repetido '{pid}'")
        perfiles[pid] = datos

        vistos: set[str] = set()
        for el in datos.get("elementos", []):
            eid = el.get("id")
            if eid in vistos:
                errores.append(f"{ruta.name}: id de elemento repetido '{eid}'")
            vistos.add(eid)

    for pid, datos in perfiles.items():
        for el in datos.get("elementos", []):
            accion = el.get("accion") or {}
            if accion.get("tipo") == "perfil" and accion.get("perfil") not in perfiles:
                errores.append(
                    f"{pid}: el elemento '{el.get('id')}' apunta al perfil "
                    f"inexistente '{accion.get('perfil')}'"
                )

    if errores:
        print("Errores en los perfiles:")
        for e in errores:
            print(f"  - {e}")
        return 1

    print(f"OK: {len(perfiles)} perfiles válidos ({', '.join(sorted(perfiles))})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
