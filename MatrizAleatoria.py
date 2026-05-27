# -*- coding: utf-8 -*-
"""
UFPS - Álgebra Lineal
Programa 1: Generación de Matrices Aleatorias y Reporte en PyLaTeX
"""

import os
import random
import sympy as sp
from pylatex import Document, Section, Subsection, Math
from pylatex.utils import NoEscape

def generar_matrices_ejemplos():
    # Fijamos una semilla para reproducibilidad o usamos aleatoriedad
    random.seed()
    
    # 1. Matriz Fila (1 x 5)
    m_fila = sp.Matrix([[random.randint(-9, 9) for _ in range(5)]])
    
    # 2. Matriz Columna (5 x 1)
    m_columna = sp.Matrix([[random.randint(-9, 9)] for _ in range(5)])
    
    # 3. Matriz Cuadrada (3 x 3)
    m_cuadrada = sp.Matrix([[random.randint(-9, 9) for _ in range(3)] for _ in range(3)])
    
    # 4. Matriz Rectangular (3 x 4)
    m_rectangular = sp.Matrix([[random.randint(-9, 9) for _ in range(4)] for _ in range(3)])
    
    # 5. Matriz Diagonal (4 x 4)
    diag_vals = [random.randint(1, 9) * random.choice([-1, 1]) for _ in range(4)]
    m_diagonal = sp.diag(*diag_vals)
    
    # 6. Matriz Triangular Superior (4 x 4)
    m_tri_sup = sp.Matrix([[random.randint(-9, 9) if j >= i else 0 for j in range(4)] for i in range(4)])
    
    # 7. Matriz Triangular Inferior (4 x 4)
    m_tri_inf = sp.Matrix([[random.randint(-9, 9) if j <= i else 0 for j in range(4)] for i in range(4)])
    
    # 8. Matriz Identidad (4 x 4)
    m_identidad = sp.eye(4)
    
    # 9. Matriz Nula (3 x 3)
    m_nula = sp.zeros(3, 3)
    
    return {
        "Fila (1x5)": m_fila,
        "Columna (5x1)": m_columna,
        "Cuadrada (3x3)": m_cuadrada,
        "Rectangular (3x4)": m_rectangular,
        "Diagonal (4x4)": m_diagonal,
        "Triangular Superior (4x4)": m_tri_sup,
        "Triangular Inferior (4x4)": m_tri_inf,
        "Identidad (4x4)": m_identidad,
        "Nula (3x3)": m_nula
    }

def generar_documento_latex():
    matrices = generar_matrices_ejemplos()
    
    # Crear documento PyLaTeX
    doc = Document('1_matrices_aleatorias')
    
    # Preámbulo académico
    doc.preamble.append(NoEscape(r'\title{\textbf{Generación de Matrices Especiales y Aleatorias}}'))
    doc.preamble.append(NoEscape(r'\author{Alvaro Fernando Gómez - UFPS}'))
    doc.preamble.append(NoEscape(r'\date{\today}'))
    doc.append(NoEscape(r'\maketitle'))
    
    with doc.create(Section('Tipos de Matrices Estudiadas')):
        doc.append(NoEscape(
            r"En álgebra lineal, las matrices se clasifican de acuerdo con sus propiedades estructurales, "
            r"dimensiones y la disposición de sus elementos. A continuación, se presentan ejemplos de los "
            r"diferentes tipos de matrices estudiadas en el curso, generadas de forma aleatoria:\\"
        ))
        
        for tipo, matriz in matrices.items():
            with doc.create(Subsection(f"Matriz {tipo}")):
                doc.append(NoEscape(f"Ejemplo representativo de una matriz de tipo {tipo.lower()}:"))
                with doc.create(Math()):
                    doc.append(NoEscape(sp.latex(matriz)))
                    
    # Generar archivos .tex y .pdf de manera segura
    print("-> Generando archivo de LaTeX (1_matrices_aleatorias.tex)...")
    doc.generate_tex()
    
    try:
        print("-> Compilando reporte PDF...")
        doc.generate_pdf(clean_tex=False, compiler='pdflatex')
        print("-> ¡Éxito! Archivo '1_matrices_aleatorias.pdf' generado correctamente.")
    except Exception as e:
        print("\n⚠️ El archivo .tex se guardó con éxito. Hubo un detalle al compilar localmente con pdflatex.")
        print("Puedes subir el archivo '1_matrices_aleatorias.tex' a Overleaf para descargarlo.")

if __name__ == "__main__":
    generar_documento_latex()