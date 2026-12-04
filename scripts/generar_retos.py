#!/usr/bin/env python3
"""Lee la primera diapositiva de cada .pptx y genera retos.js / retos.json.

Uso (desde la raíz del repo):  python3 scripts/generar_retos.py
Requiere: pip install python-pptx
Los .pptx no se suben a GitHub (.gitignore); lo que se publica es retos.js.
"""
import json
from pathlib import Path
from pptx import Presentation

RAIZ = Path(__file__).resolve().parent.parent
MARCA_SERVICIOS = "SERVICIOS AWS"


def textos(slide):
    out = []
    for sh in slide.shapes:
        if sh.has_text_frame:
            t = sh.text_frame.text.strip()
            if t:
                out.append(t)
    return out


def leer_reto(pptx: Path):
    t = textos(Presentation(pptx).slides[0])
    servicios, detalle = [], {}
    if MARCA_SERVICIOS in t:
        idx = t.index(MARCA_SERVICIOS)
        cabecera = t[:idx]
        for linea in t[idx + 1:]:
            nombre, _, desc = linea.partition("·")
            nombre = nombre.strip()
            servicios.append(nombre)
            detalle[nombre] = desc.strip()
    else:
        cabecera = t
    categoria, titulo, descripcion = "", pptx.stem, ""
    if cabecera and cabecera[0].upper().startswith("AWS JAM"):
        categoria = cabecera[0].split("·", 1)[-1].strip().capitalize()
        cabecera = cabecera[1:]
    if cabecera:
        titulo = " ".join(cabecera[0].split())
    if len(cabecera) > 1:
        descripcion = " ".join(cabecera[1].split())

    carpeta = pptx.parent
    archivos = [p.relative_to(RAIZ).as_posix() for p in sorted(carpeta.iterdir())
                if p.is_file() and p.suffix.lower() in {".pdf", ".yaml", ".yml", ".json", ".md"}]
    return {
        "id": carpeta.name,
        "titulo": titulo,
        "categoria": categoria,
        "descripcion": descripcion,
        "servicios": servicios,
        "detalleServicios": detalle,
        "carpeta": carpeta.relative_to(RAIZ).as_posix(),
        "archivos": archivos,
    }


def main():
    retos = [leer_reto(p) for p in sorted(RAIZ.rglob("*.pptx"))
             if not p.name.startswith("~$")]
    retos.sort(key=lambda r: r["titulo"].lower())
    datos = json.dumps(retos, ensure_ascii=False, indent=2)
    (RAIZ / "retos.json").write_text(datos + "\n", encoding="utf-8")
    (RAIZ / "retos.js").write_text(
        "// Generado por scripts/generar_retos.py. No editar a mano.\n"
        f"window.RETOS = {datos};\n", encoding="utf-8")
    print(f"{len(retos)} reto(s) generados")
    for r in retos:
        print(f" - {r['titulo']}: {', '.join(r['servicios'])}")


if __name__ == "__main__":
    main()
