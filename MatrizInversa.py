# -*- coding: utf-8 -*-
"""
UFPS - Álgebra Lineal
Programa 3: Cálculo de Matriz Inversa por Adjunta Paso a Paso en PyLaTeX
"""

import sympy as sp
from pylatex import Document, Section, Math
from pylatex.utils import NoEscape

def obtener_submatriz(matriz, fila, columna):
    """
    Función auxiliar robusta para obtener la submatriz (menor) de forma compatible
    con cualquier versión de SymPy (minor_matrix o minorMatrix).
    """
    if hasattr(matriz, 'minor_matrix'):
        return matriz.minor_matrix(fila, columna)
    elif hasattr(matriz, 'minorMatrix'):
        return matriz.minorMatrix(fila, columna)
    else:
        # Fallback manual en caso de que ocurra algún cambio inesperado de API
        filas = [x for x in range(matriz.rows) if x != fila]
        columnas = [x for x in range(matriz.cols) if x != columna]
        return matriz.extract(filas, columnas)

def calcular_matriz_inversa_completa(matriz_datos):
    A = sp.Matrix(matriz_datos)
    n = A.rows
    det_total = A.det()
    
    doc = Document('3_matriz_inversa')
    
    doc.preamble.append(NoEscape(r'\title{\textbf{Inversión de Matrices por el Método de la Adjunta}}'))
    doc.preamble.append(NoEscape(r'\author{Procedimiento Paso a Paso - Alvaro Gómez - UFPS}'))
    doc.preamble.append(NoEscape(r'\date{\today}'))
    doc.append(NoEscape(r'\maketitle'))
    
    with doc.create(Section('Análisis de Invertibilidad')):
        doc.append(NoEscape(r"Dada la matriz original $A$:\vspace{0.3cm}"))
        with doc.create(Math()):
            doc.append(NoEscape(r"A = " + sp.latex(A)))
            
        doc.append(NoEscape(f"Calculamos en primer lugar su determinante: $|A| = {det_total}$. "))
        if det_total == 0:
            doc.append(NoEscape(r"Como el determinante es $0$, la matriz es singular y \textbf{no posee inversa}."))
            doc.generate_tex()
            try:
                doc.generate_pdf(clean_tex=False, compiler='pdflatex')
            except Exception:
                pass
            return
        else:
            doc.append(NoEscape(r"Como $|A| \neq 0$, se garantiza que la matriz es invertible ($A^{-1}$ existe)."))

    # 1. Matriz de Cofactores paso a paso
    matriz_cofactores = sp.Matrix.zeros(n, n)
    with doc.create(Section('1. Cálculo de la Matriz de Cofactores')):
        doc.append(NoEscape(
            r"Calculamos el cofactor para cada posición mediante la fórmula: $C_{ij} = (-1)^{i+j} \cdot |M_{ij}|$, "
            r"donde $M_{ij}$ representa la submatriz resultante al eliminar la fila $i$ y columna $j$:\\"
        ))
        
        for i in range(n):
            for j in range(n):
                # Uso de la función compatible definida al inicio
                sub_matriz = obtener_submatriz(A, i, j)
                det_menor = sub_matriz.det()
                signo = (-1)**(i + j)
                valor_cofactor = signo * det_menor
                matriz_cofactores[i, j] = valor_cofactor
                
                formula_cofactor = (
                    r"C_{" + str(i+1) + str(j+1) + r"} = (-1)^{" + str(i+1) + r"+" + str(j+1) + r"} \cdot "
                    r"\det" + sp.latex(sub_matriz) + r" = (" + str(signo) + r") \cdot \left(" + sp.latex(det_menor) + r"\right) = " + sp.latex(valor_cofactor)
                )
                
                doc.append(NoEscape(r"\vspace{0.2cm}\noindent Posición $C_{" + str(i+1) + str(j+1) + r"}$:"))
                with doc.create(Math()):
                    doc.append(NoEscape(formula_cofactor))
        
        doc.append(NoEscape(r"\vspace{0.4cm}\noindent Reuniendo todos los términos, obtenemos la matriz de cofactores $C$:"))
        with doc.create(Math()):
            doc.append(NoEscape(r"C = " + sp.latex(matriz_cofactores)))

    # 2. Matriz Adjunta
    matriz_adjunta = matriz_cofactores.T
    with doc.create(Section('2. Obtención de la Matriz Adjunta')):
        doc.append(NoEscape(
            r"La matriz adjunta, denotada como $Adj(A)$, corresponde a la transpuesta de la "
            r"matriz de cofactores calculada previamente ($C^T$):\vspace{0.3cm}"
        ))
        with doc.create(Math()):
            doc.append(NoEscape(r"Adj(A) = C^T = " + sp.latex(matriz_adjunta)))

    # 3. Matriz Inversa Final
    matriz_inversa = A.inv()
    with doc.create(Section('3. Obtención de la Matriz Inversa')):
        doc.append(NoEscape(
            r"Aplicamos la relación general para el cálculo de la inversa utilizando el determinante "
            r"y la matriz adjunta:\vspace{0.3cm}"
        ))
        with doc.create(Math()):
            doc.append(NoEscape(r"A^{-1} = \frac{1}{|A|} \cdot Adj(A)"))
            
        doc.append(NoEscape(r"Sustituyendo los valores numéricos correspondientes:"))
        with doc.create(Math()):
            doc.append(NoEscape(
                r"A^{-1} = \frac{1}{" + sp.latex(det_total) + r"} \cdot " + sp.latex(matriz_adjunta) + 
                r" = " + sp.latex(matriz_inversa)
            ))

    # Guardar y compilar
    print("-> Generando archivo de LaTeX (3_matriz_inversa.tex)...")
    doc.generate_tex()
    print("-> ¡Archivo de código fuente guardado correctamente!")
    
    try:
        print("-> Compilando reporte PDF...")
        doc.generate_pdf(clean_tex=False, compiler='pdflatex')
        print("-> ¡Éxito! Archivo '3_matriz_inversa.pdf' generado correctamente.")
    except Exception as e:
        print("\n⚠️ El archivo .tex se guardó con éxito. Hubo un detalle al compilar localmente.")
        print("Puedes subir '3_matriz_inversa.tex' a Overleaf para generar el PDF.")

# Matriz invertible para el desarrollo del ejercicio
matriz_invertible = [
    [1, 0, 2],
    [2, -1, 3],
    [4, 1, 8]
]

if __name__ == "__main__":
    calcular_matriz_inversa_completa(matriz_invertible)