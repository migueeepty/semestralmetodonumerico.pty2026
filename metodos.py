"""
UNIVERSIDAD DE PANAMÁ
FACULTAD DE INFORMÁTICA, ELECTRÓNICA Y COMUNICACIÓN
LICENCIATURA EN DESARROLLO WEB
PROYECTO SEMESTRAL DE MÉTODO NUMÉRICO
Realizado por: Miguel Zaldivar - 8-998-1754

Este archivo contiene las FUNCIONES (algoritmos) de cada método numérico.
El archivo main.py importa estas funciones y arma el menú.
"""

import math


# =====================================================================
# UTILIDADES
# =====================================================================

def crear_funcion(expresion):
    """
    Convierte un texto tipo 'x**2 - 4' en una función matemática f(x)
    que se puede evaluar. Permite usar: sin, cos, tan, exp, log, log10,
    sqrt, pi, e, abs.

    Ejemplo:
        f = crear_funcion("x**2 - 4")
        f(2)  ->  0.0
    """
    entorno = {
        "sin": math.sin, "cos": math.cos, "tan": math.tan,
        "exp": math.exp, "log": math.log, "log10": math.log10,
        "sqrt": math.sqrt, "pi": math.pi, "e": math.e, "abs": abs
    }

    def f(x):
        entorno_local = dict(entorno)
        entorno_local["x"] = x
        # __builtins__ vacío = evaluación un poco más segura
        return eval(expresion, {"__builtins__": {}}, entorno_local)

    return f


def derivada_numerica(f, x, h=1e-6):
    """
    Aproxima f'(x) usando el método de diferencias centrales.
    Se usa cuando el usuario no quiere escribir la derivada a mano
    (por ejemplo, en Newton-Raphson).
    """
    return (f(x + h) - f(x - h)) / (2 * h)


def formato_cifras_significativas(numero, cifras=4):
    """
    Devuelve 'numero' como texto, redondeado a la cantidad de CIFRAS
    SIGNIFICATIVAS indicada (normalmente 3 o 4 en un curso de métodos
    numéricos).

    Ejemplos:
        formato_cifras_significativas(3.14159, 3)  -> "3.14"
        formato_cifras_significativas(1523.789, 4) -> "1524"
        formato_cifras_significativas(0.0004521, 3) -> "0.000452"

    Internamente usa el formato 'g' de Python, que ya maneja cifras
    significativas de forma nativa.
    """
    try:
        return f"{float(numero):.{cifras}g}"
    except (TypeError, ValueError):
        return str(numero)


# =====================================================================
# 1. ERROR ABSOLUTO
# =====================================================================

def error_absoluto(valor_real, valor_aprox):
    """
    Ea = | Valor_real - Valor_aproximado |

    Mide, en las mismas unidades del dato, qué tan lejos está el valor
    aproximado del valor real.
    """
    return abs(valor_real - valor_aprox)


# =====================================================================
# 2. ERROR RELATIVO
# =====================================================================

def error_relativo(valor_real, valor_aprox):
    """
    Er = | Valor_real - Valor_aproximado | / | Valor_real |

    Mide el error en proporción al valor real. Multiplicado por 100
    se obtiene el error relativo porcentual.
    """
    if valor_real == 0:
        raise ValueError("El valor real no puede ser 0 para el error relativo.")
    return abs(valor_real - valor_aprox) / abs(valor_real)


# =====================================================================
# 3. MÉTODO DE BISECCIÓN
# =====================================================================

def biseccion(expresion, a, b, tol=1e-6, max_iter=100):
    """
    Busca una raíz de f(x) = 0 dentro del intervalo [a, b], siempre que
    f(a) y f(b) tengan signos opuestos (Teorema de Bolzano).

    En cada iteración se parte el intervalo a la mitad:
        c = (a + b) / 2
    y se decide en cuál de las dos mitades sigue estando la raíz.

    Devuelve: (raiz_aproximada, tabla_de_iteraciones)
    """
    f = crear_funcion(expresion)
    if f(a) * f(b) >= 0:
        raise ValueError("f(a) y f(b) deben tener signos opuestos.")

    tabla = []
    c = a
    for i in range(1, max_iter + 1):
        c = (a + b) / 2
        fc = f(c)
        error = abs(b - a) / 2
        tabla.append((i, a, b, c, fc, error))

        if abs(fc) < tol or error < tol:
            break

        if f(a) * fc < 0:
            b = c
        else:
            a = c

    return c, tabla


# =====================================================================
# 4. MÉTODO DE NEWTON-RAPHSON
# =====================================================================

def newton_raphson(expresion, x0, tol=1e-6, max_iter=100, derivada_expr=None):
    """
    Fórmula de iteración:
        x_(n+1) = x_n - f(x_n) / f'(x_n)

    Si el usuario no da la derivada como texto, se aproxima numéricamente.

    Devuelve: (raiz_aproximada, tabla_de_iteraciones)
    """
    f = crear_funcion(expresion)
    if derivada_expr:
        df = crear_funcion(derivada_expr)
    else:
        df = lambda x: derivada_numerica(f, x)

    tabla = []
    x_actual = x0
    for i in range(1, max_iter + 1):
        fx = f(x_actual)
        dfx = df(x_actual)
        if dfx == 0:
            raise ZeroDivisionError("La derivada dio 0, el método no puede continuar.")

        x_siguiente = x_actual - fx / dfx
        error = abs(x_siguiente - x_actual)
        tabla.append((i, x_actual, fx, dfx, x_siguiente, error))

        if error < tol:
            return x_siguiente, tabla
        x_actual = x_siguiente

    return x_actual, tabla


# =====================================================================
# 5. MÉTODO DE LA SECANTE
# =====================================================================

def secante(expresion, x0, x1, tol=1e-6, max_iter=100):
    """
    Fórmula de iteración:
        x_(n+1) = x_n - f(x_n) * (x_n - x_(n-1)) / (f(x_n) - f(x_(n-1)))

    Parecido a Newton-Raphson, pero NO necesita la derivada: usa dos
    puntos iniciales (x0, x1) para aproximar la pendiente.

    Devuelve: (raiz_aproximada, tabla_de_iteraciones)
    """
    f = crear_funcion(expresion)
    tabla = []
    for i in range(1, max_iter + 1):
        f0, f1 = f(x0), f(x1)
        if (f1 - f0) == 0:
            raise ZeroDivisionError("División por cero en el método de la secante.")

        x2 = x1 - f1 * (x1 - x0) / (f1 - f0)
        error = abs(x2 - x1)
        tabla.append((i, x0, x1, f0, f1, x2, error))

        if error < tol:
            return x2, tabla
        x0, x1 = x1, x2

    return x1, tabla


# =====================================================================
# 6. ELIMINACIÓN GAUSSIANA
# =====================================================================

def eliminacion_gaussiana(A, b):
    """
    Resuelve el sistema de ecuaciones Ax = b.

    Paso 1: se arma la matriz aumentada [A|b]
    Paso 2: se convierte en una matriz triangular superior (ceros
            debajo de la diagonal principal) usando operaciones
            de fila.
    Paso 3: se resuelve por SUSTITUCIÓN HACIA ATRÁS (de abajo hacia
            arriba).

    A: lista de listas (matriz de coeficientes, n x n)
    b: lista (vector de términos independientes, tamaño n)

    Devuelve: (solucion, pasos) -> 'pasos' guarda la matriz aumentada
              en cada etapa de la reducción, para poder mostrarlas.
    """
    n = len(A)
    M = [fila[:] + [b[i]] for i, fila in enumerate(A)]
    pasos = [[fila[:] for fila in M]]

    for k in range(n):
        # Pivoteo parcial simple: si el pivote es 0, se intercambia de fila
        if M[k][k] == 0:
            for f in range(k + 1, n):
                if M[f][k] != 0:
                    M[k], M[f] = M[f], M[k]
                    break

        for i in range(k + 1, n):
            factor = M[i][k] / M[k][k]
            for j in range(k, n + 1):
                M[i][j] -= factor * M[k][j]

        pasos.append([fila[:] for fila in M])

    # Sustitución hacia atrás
    x = [0] * n
    for i in range(n - 1, -1, -1):
        suma = sum(M[i][j] * x[j] for j in range(i + 1, n))
        x[i] = (M[i][n] - suma) / M[i][i]

    return x, pasos


# =====================================================================
# 7. GAUSS-JORDAN
# =====================================================================

def gauss_jordan(A, b):
    """
    Resuelve el sistema Ax = b de forma parecida a Eliminación
    Gaussiana, pero en vez de detenerse en la matriz triangular
    superior, se sigue reduciendo hasta obtener la MATRIZ IDENTIDAD.
    Así la solución queda directamente en la última columna, sin
    necesidad de sustitución hacia atrás.

    Devuelve: (solucion, pasos)
    """
    n = len(A)
    M = [fila[:] + [b[i]] for i, fila in enumerate(A)]
    pasos = [[fila[:] for fila in M]]

    for k in range(n):
        if M[k][k] == 0:
            for f in range(k + 1, n):
                if M[f][k] != 0:
                    M[k], M[f] = M[f], M[k]
                    break

        pivote = M[k][k]
        M[k] = [val / pivote for val in M[k]]

        for i in range(n):
            if i != k:
                factor = M[i][k]
                M[i] = [M[i][j] - factor * M[k][j] for j in range(n + 1)]

        pasos.append([fila[:] for fila in M])

    x = [M[i][n] for i in range(n)]
    return x, pasos
