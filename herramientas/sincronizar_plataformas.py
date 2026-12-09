#!/usr/bin/env python3
"""Genera las copias por plataforma a partir de las fuentes únicas del kit.

Fuentes (lo único que se edita a mano):
  agentes/*.md, jurado/*.md, skills/*/SKILL.md, contexto/*.md, plantillas/*.md, AGENTS.md

Genera:
  .claude/agents/<name>.md      subagentes de Claude Code
  .claude/skills/<skill>/       skills de Claude Code
  chatgpt/conocimiento/*        archivos para subir a un Proyecto de ChatGPT, un GPT personalizado
                                o un Proyecto de Claude.ai (máximo 20 archivos)

Uso: python3 herramientas/sincronizar_plataformas.py
"""
import glob
import os
import re
import shutil

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
# Modelo de los subagentes de Claude Code: el alias «opus» apunta siempre al Opus más reciente.
MODELO_CLAUDE = "opus"
ESFUERZO_CLAUDE = "high"


def leer(rel):
    with open(os.path.join(RAIZ, rel), encoding="utf-8") as f:
        return f.read()


def escribir(rel, texto):
    ruta = os.path.join(RAIZ, rel)
    os.makedirs(os.path.dirname(ruta), exist_ok=True)
    with open(ruta, "w", encoding="utf-8") as f:
        f.write(texto)


def frontmatter(texto):
    m = re.match(r"^---\n(.*?)\n---\n", texto, re.S)
    datos = {}
    if m:
        for linea in m.group(1).splitlines():
            if ":" in linea:
                k, v = linea.split(":", 1)
                datos[k.strip()] = v.strip()
    return datos, texto[m.end():] if m else texto


def sin_frontmatter(texto):
    return frontmatter(texto)[1].strip()


def claude():
    destino = os.path.join(RAIZ, ".claude", "agents")
    shutil.rmtree(destino, ignore_errors=True)
    n = 0
    for archivo in sorted(glob.glob(os.path.join(RAIZ, "agentes", "*.md")) + glob.glob(os.path.join(RAIZ, "jurado", "*.md"))):
        texto = open(archivo, encoding="utf-8").read()
        datos, cuerpo = frontmatter(texto)
        if "name" not in datos:
            continue
        cabecera = (f"---\nname: {datos['name']}\ndescription: {datos.get('description', '')}\n"
                    f"model: {MODELO_CLAUDE}\neffort: {ESFUERZO_CLAUDE}\n---\n")
        nota = f"<!-- Generado desde {os.path.relpath(archivo, RAIZ)} por herramientas/sincronizar_plataformas.py. Edita la fuente. -->\n"
        escribir(os.path.join(".claude", "agents", datos["name"] + ".md"), cabecera + nota + cuerpo)
        n += 1
    sk = os.path.join(RAIZ, ".claude", "skills")
    shutil.rmtree(sk, ignore_errors=True)
    shutil.copytree(os.path.join(RAIZ, "skills"), sk)
    print(f"Claude Code: {n} subagentes y {len(os.listdir(sk))} skills")


def unir(titulo, archivos, nivel="#"):
    partes = [f"# {titulo}\n"]
    for rel in archivos:
        partes.append(f"\n\n{nivel}# ── Archivo: {rel} ──\n\n" + sin_frontmatter(leer(rel)))
    return "\n".join(partes) + "\n"


def unir_textos(c):
    """Une el texto completo de los documentos (carpeta textos/) en dos archivos de conocimiento."""
    grupos = {
        "15_textos_completos_normativa_UNI_y_FIIS.md": ("Texto completo de los documentos UNI y FIIS",
            ["textos/documentos_uni/01_Reglamentos_UNI", "textos/documentos_uni/02_FIIS", "textos/documentos_uni/03_Repositorio_UNI",
             "textos/documentos_uni/04_Plantillas_Word", "textos/documentos_uni/05_Subvenciones_y_Concursos"]),
        "16_textos_completos_normativa_nacional_y_referencias.md": ("Texto completo de la normativa nacional y guías de otras facultades",
            ["textos/documentos_uni/07_Normativa_Nacional", "textos/documentos_uni/06_Referencia_Otras_Facultades"]),
    }
    for nombre, (titulo, carpetas) in grupos.items():
        partes = [f"# {titulo}\n\nTexto extraído de los documentos originales (los marcados OCR pueden tener errores; ante dudas, manda el original).\n"]
        for carpeta in carpetas:
            for base, _, archivos in sorted(os.walk(os.path.join(RAIZ, carpeta))):
                for a in sorted(archivos):
                    rel = os.path.relpath(os.path.join(base, a), RAIZ)
                    original = rel.replace("textos/", "", 1)
                    partes.append(f"\n\n## ── Documento: {original.rsplit('.', 1)[0]} ──\n\n" + leer(rel))
        escribir(os.path.join(c, nombre), "\n".join(partes))


def chatgpt():
    c = "chatgpt/conocimiento"
    shutil.rmtree(os.path.join(RAIZ, c), ignore_errors=True)
    agentes = sorted(os.path.relpath(p, RAIZ) for p in glob.glob(os.path.join(RAIZ, "agentes", "*.md")))
    jurado = sorted(os.path.relpath(p, RAIZ) for p in glob.glob(os.path.join(RAIZ, "jurado", "*.md")))
    bloques = {
        "01_reglas_y_mapa.md": ("Reglas, mapa de agentes y skills (AGENTS.md)", ["AGENTS.md"]),
        "02_normativa_uni.md": ("Normativa UNI, líneas de investigación y protocolo de aprobación",
                                ["contexto/01_normativa_uni.md", "contexto/05_lineas_investigacion_fiis.md", "contexto/06_protocolo_aprobacion.md"]),
        "03_formato_y_estructura.md": ("Formato UNI y estructura de plan, tesis y TSP", ["contexto/02_formato_uni.md", "contexto/03_estructura_tesis_fiis.md"]),
        "04_perfil_asesora.md": ("Perfil de trabajos asesorados por la profesora Valdivia", ["contexto/04_perfil_asesora.md"]),
        "05_agentes_etapas_00_a_07.md": ("Agentes por etapa: coordinador a plan de tesis", [a for a in agentes if re.search(r"/0[0-7]-", a)]),
        "06_agentes_etapas_08_a_17.md": ("Agentes por etapa: capítulo III a sustentación, TSP y mejora de tesis avanzada", [a for a in agentes if not re.search(r"/0[0-7]-", a)]),
        "07_jurado_simulado.md": ("Jurado simulado", ["skills/tesis-uni-jurado/SKILL.md"] + jurado + ["plantillas/informe_observaciones_jurado.md"]),
        "08_skills_tesis.md": ("Skills del kit de tesis", ["skills/tesis-uni-asistente/SKILL.md", "skills/tesis-uni-matriz-consistencia/SKILL.md",
                                                          "skills/tesis-uni-antecedentes/SKILL.md", "skills/tesis-uni-formato/SKILL.md"]),
        "09_skills_investigacion.md": ("Skills de búsqueda, revisión de literatura y verificación de citas",
                                       ["skills/buscar-papers-ingenieria/SKILL.md", "skills/revision-literatura-ingenieria/SKILL.md", "skills/verificar-citas/SKILL.md"]),
        "10_skill_revision_sistematica.md": ("Skill de revisión sistemática PRISMA", ["skills/revision-sistematica-prisma-agentes/SKILL.md"]),
        "11_skills_redaccion.md": ("Skills de paráfrasis honesta y estilo", ["skills/parafrasear-similitud/SKILL.md", "skills/humanizer/SKILL.md"]),
        "12_plantillas.md": ("Plantillas de trabajo", sorted(os.path.relpath(p, RAIZ) for p in glob.glob(os.path.join(RAIZ, "plantillas", "*.md")))),
        "13_texto_RR_3549-2024_reglamento.md": ("Texto (OCR) del Reglamento RR 3549-2024", ["contexto/normativa_ocr/RR_3549-2024_Reglamento_Otorgamiento_Bachiller_y_Titulo_Profesional_VIGENTE.txt"]),
        "14_texto_RR_1439-2023_formato.md": ("Texto (OCR) de la RR 1439-2023 Formato de presentación", ["contexto/normativa_ocr/RR_1439-2023_Formato_de_Presentacion_de_Tesis_UNI.txt"]),
    }
    for nombre, (titulo, archivos) in bloques.items():
        escribir(os.path.join(c, nombre), unir(titulo, archivos))
    unir_textos(c)
    binarios = {
        "17_Plantilla_Tesis_APA_UNI.docx": "documentos_uni/04_Plantillas_Word/Plantilla_Tesis_APA_Titulo_Profesional.docx",
        "18_Formato_Referencial_Plan_de_Tesis.pdf": "documentos_uni/04_Plantillas_Word/Formato_Referencial_Plan_de_Tesis.pdf",
        "19_Tesis_FIIS_2025_referencia_estructura.pdf": "datos/asesora_gloria_valdivia/pdf_acceso_abierto/2025_Modelo_Lean_para_mejorar_la_efectividad_de_los_procesos_en_una_empresa.pdf",
    }
    for nombre, rel in binarios.items():
        shutil.copy(os.path.join(RAIZ, rel), os.path.join(RAIZ, c, nombre))
    total = len(os.listdir(os.path.join(RAIZ, c)))
    tam = sum(os.path.getsize(os.path.join(RAIZ, c, f)) for f in os.listdir(os.path.join(RAIZ, c)))
    print(f"ChatGPT / Claude.ai: {total} archivos de conocimiento ({tam/1e6:.1f} MB) en {c}/")
    instrucciones = leer("chatgpt/instrucciones.md")
    print(f"Instrucciones: {len(instrucciones)} caracteres (límite de un GPT personalizado: 8000)")


if __name__ == "__main__":
    claude()
    chatgpt()
