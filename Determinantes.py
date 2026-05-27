# -*- coding: utf-8 -*-
"""
UFPS - Álgebra Lineal
Programa 2: Cálculo de Determinante por Gauss Paso a Paso en PyLaTeX
"""

import sympy as sp
from pylatex import Document, Section, Math
from pylatex.utils import NoEscape

def calcular_determinante_gauss(matriz_datos):
    M = sp.Matrix(matriz_datos)
    n = M.rows
    
    doc = Document('2_determinante_gauss')
    
    doc.preamble.append(NoEscape(r'\title{\textbf{Cálculo del Determinante mediante Reducción de Gauss}}'))
    doc.preamble.append(NoEscape(r'\author{Procedimiento Paso a Paso - Alvaro Gómez - UFPS}'))
    doc.preamble.append(NoEscape(r'\date{\today}'))
    doc.append(NoEscape(r'\maketitle'))
    
    with doc.create(Section('Proceso de Eliminación Gaussiana')):
        doc.append(NoEscape(r"Dada la matriz original $A$:\vspace{0.3cm}"))
        with doc.create(Math()):
            doc.append(NoEscape(r"A = " + sp.latex(M)))
            
        factor_signo = 1
        paso = 1
        
        # Algoritmo de Gauss registrando operaciones de fila
        for i in range(n):
            if M[i, i] == 0:
                for k in range(i + 1, n):
                    if M[k, i] != 0:
                        M.row_swap(i, k)
                        factor_signo *= -1
                        
                        texto_paso = (
                            r"\vspace{0.4cm}\noindent\textbf{Paso " + str(paso) + r":} Intercambio de filas: "
                            r"$F_{" + str(i+1) + r"} \leftrightarrow F_{" + str(k+1) + r"}$. "
                            r"El determinante cambia de signo (Factor de signo acumulado: " + str(factor_signo) + r")."
                        )
                        doc.append(NoEscape(texto_paso))
                        with doc.create(Math()):
                            doc.append(NoEscape(sp.latex(M)))
                        paso += 1
                        break
                        
            for j in range(i + 1, n):
                if M[j, i] != 0:
                    multiplicador = M[j, i] / M[i, i]
                    M.row_op(j, lambda val, col: val - multiplicador * M[i, col])
                    
                    operacion_latex = r"F_{" + str(j+1) + r"} \rightarrow F_{" + str(j+1) + r"} - \left(" + sp.latex(multiplicador) + r"\right) F_{" + str(i+1) + r"}"
                    
                    texto_paso = (
                        r"\vspace{0.4cm}\noindent\textbf{Paso " + str(paso) + r":} Operación elemental: "
                        r"$" + operacion_latex + r"$"
                    )
                    doc.append(NoEscape(texto_paso))
                    with doc.create(Math()):
                        doc.append(NoEscape(sp.latex(M)))
                    paso += 1

    with doc.create(Section('Cálculo del Determinante Final')):
        doc.append(NoEscape(
            r"Una vez que la matriz se encuentra en su forma triangular superior, su determinante es igual al "
            r"producto de todos los elementos localizados en la diagonal principal, multiplicado por el "
            r"factor de signo acumulado por los intercambios de filas anteriores:\vspace{0.3cm}"
        ))
        
        elementos_diagonales = [r"\left(" + sp.latex(M[k, k]) + r"\right)" for k in range(n)]
        
        if factor_signo == -1:
            operacion_string = r"|A| = (-1) \cdot " + r" \cdot ".join(elementos_diagonales)
        else:
            operacion_string = r"|A| = " + r" \cdot ".join(elementos_diagonales)
            
        det_final = factor_signo * M.det()
        
        with doc.create(Math()):
            doc.append(NoEscape(operacion_string + r" = " + sp.latex(det_final)))

    # Guardar y compilar
    print("-> Generando archivo de LaTeX (2_determinante_gauss.tex)...")
    doc.generate_tex()
    
    try:
        print("-> Compilando reporte PDF...")
        doc.generate_pdf(clean_tex=False, compiler='pdflatex')
        print("-> ¡Éxito! Archivo '2_determinante_gauss.pdf' generado correctamente.")
    except Exception as e:
        print("\n⚠️ El archivo .tex se guardó con éxito. Hubo un detalle al compilar localmente.")
        print("Puedes subir '2_determinante_gauss.tex' a Overleaf para generar el PDF.")

# Matriz del ejercicio UFPS
matriz_ejercicio = [
    [3, 2, -1],
    [5, 1,  4],
    [2, 0,  2]
]

if __name__ == "__main__":
    calcular_determinante_gauss(matriz_ejercicio)