#!/usr/bin/env python3
"""Lee la primera diapositiva de cada .pptx y genera retos.js / retos.json.

Uso (desde la raíz del repo):  python3 scripts/generar_retos.py
Requiere: pip install python-pptx
Los .pptx no se suben a GitHub (.gitignore); lo que se publica es retos.js.
"""
import hashlib
import json
import re
from pathlib import Path
try:
    from pptx import Presentation
except ModuleNotFoundError:
    raise SystemExit(
        "Falta la librería python-pptx. Instálala con:\n"
        "  python3 -m venv .venv && source .venv/bin/activate\n"
        "  pip install -r requirements.txt"
    )

RAIZ = Path(__file__).resolve().parent.parent
MARCAS_SERVICIOS = {"SERVICIOS AWS", "SERVICIOS QUE SE TRABAJAN"}
IGNORAR = {"venv", "env", "node_modules", "__pycache__", "scripts"}


def textos(slide):
    out = []
    for sh in slide.shapes:
        if sh.has_text_frame:
            t = sh.text_frame.text.strip()
            if t:
                out.append(t)
    return out


# Nombres canónicos: así "S3" y "Amazon S3" son el mismo filtro en la web.
# Añade aquí los alias que vayan apareciendo en nuevas presentaciones.
ALIAS = {
    "ec2": "Amazon EC2",
    "s3": "Amazon S3",
    "lambda": "AWS Lambda",
    "rekognition": "Amazon Rekognition",
    "dynamodb": "Amazon DynamoDB",
    "alb": "Elastic Load Balancing (ALB)",
    "elb": "Elastic Load Balancing (ALB)",
    "vpc": "Amazon VPC",
    "iam": "AWS IAM",
    "cloudformation": "AWS CloudFormation",
    "cloudwatch": "Amazon CloudWatch",
    "codepipeline": "AWS CodePipeline",
    "codebuild": "AWS CodeBuild",
    "codecommit": "AWS CodeCommit",
    "codedeploy": "AWS CodeDeploy",
    "sns": "Amazon SNS",
    "sqs": "Amazon SQS",
    "api gateway": "Amazon API Gateway",
    "rds": "Amazon RDS",
    "ecs": "Amazon ECS",
    "ecr": "Amazon ECR",
    "cloudfront": "Amazon CloudFront",
    "eventbridge": "Amazon EventBridge",
    "step functions": "AWS Step Functions",
    "transit gateway": "AWS Transit Gateway",
    "systems manager": "AWS Systems Manager",
}


def canonico(nombre: str) -> str:
    n = " ".join(nombre.split())
    clave = n.lower()
    for pref in ("amazon ", "aws "):
        if clave.startswith(pref):
            clave = clave[len(pref):]
    return ALIAS.get(clave, n)


def leer_reto(pptx: Path):
    prs = Presentation(pptx)
    if not len(prs.slides):
        raise ValueError("no tiene diapositivas")
    t = textos(prs.slides[0])
    servicios, detalle = [], {}

    def anadir(nombre, desc=""):
        nombre = canonico(nombre)
        if nombre and nombre not in servicios:
            servicios.append(nombre)
            if desc:
                detalle[nombre] = desc

    marca = next((i for i, x in enumerate(t) if x.strip().upper() in MARCAS_SERVICIOS), None)
    if marca is not None:
        # Formato A: "SERVICIOS AWS" y debajo un cuadro por servicio "Servicio · descripción"
        cabecera = t[:marca]
        for linea in t[marca + 1:]:
            nombre, _, desc = linea.partition("·")
            anadir(nombre.strip(), desc.strip())
    else:
        # Formato B: una línea "S3 · Lambda · Rekognition · DynamoDB" (la última que haya)
        cabecera = t
        lineas = [x for x in t[1:] if "·" in x and "\n" not in x.strip()
                  and not x.upper().startswith("AWS JAM")]
        if lineas:
            for nombre in lineas[-1].split("·"):
                anadir(nombre.strip())
            cabecera = [x for x in t if x != lineas[-1]]

    categoria, titulo, descripcion = "", pptx.stem, ""
    # Antetítulo en mayúsculas ("AWS JAM · REDES", "AWS SKILL BUILDER · ...", "ML / IA"):
    # no es el título. Si lleva "·", lo que va detrás es la categoría.
    if len(cabecera) > 1 and cabecera[0].isupper() and "\n" not in cabecera[0].strip():
        if "·" in cabecera[0] or not cabecera[0].startswith("AWS"):
            categoria = cabecera[0].split("·", 1)[-1].strip()
            if categoria.isupper() and any(len(w) > 3 for w in categoria.split()):
                categoria = categoria.capitalize()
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
    retos = []
    for p in sorted(RAIZ.rglob("*.pptx")):
        rel = p.relative_to(RAIZ)
        # Saltar carpetas ocultas (.venv, .git…), dependencias y temporales de PowerPoint
        if any(parte.startswith(".") or parte in IGNORAR for parte in rel.parts[:-1]):
            continue
        if p.name.startswith("~$"):
            continue
        try:
            reto = leer_reto(p)
        except Exception as e:  # presentación vacía o dañada: avisar y seguir
            print(f"AVISO: se omite {rel}: {e}")
            continue
        if not reto["servicios"]:
            print(f"AVISO: {rel} no tiene servicios en la primera diapositiva")
        retos.append(reto)
    retos.sort(key=lambda r: r["titulo"].lower())
    datos = json.dumps(retos, ensure_ascii=False, indent=2)
    (RAIZ / "retos.json").write_text(datos + "\n", encoding="utf-8")
    (RAIZ / "retos.js").write_text(
        "// Generado por scripts/generar_retos.py. No editar a mano.\n"
        f"window.RETOS = {datos};\n", encoding="utf-8")
    # Versión en la URL de retos.js: así el navegador no usa una copia antigua de la caché
    version = hashlib.sha1(datos.encode("utf-8")).hexdigest()[:10]
    index = RAIZ / "index.html"
    html = index.read_text(encoding="utf-8")
    nuevo = re.sub(r'<script src="retos\.js(\?v=[0-9a-f]+)?"></script>',
                   f'<script src="retos.js?v={version}"></script>', html)
    if nuevo != html:
        index.write_text(nuevo, encoding="utf-8")
    print(f"{len(retos)} reto(s) generados")
    for r in retos:
        print(f" - {r['titulo']}: {', '.join(r['servicios'])}")


if __name__ == "__main__":
    main()
