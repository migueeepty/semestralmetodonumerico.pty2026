"""
UNIVERSIDAD DE PANAMÁ
FACULTAD DE INFORMÁTICA, ELECTRÓNICA Y COMUNICACIÓN
LICENCIATURA EN DESARROLLO WEB
PROYECTO SEMESTRAL DE MÉTODO NUMÉRICO
Realizado por: Miguel Zaldivar - 8-998-1754

Cómo ejecutar:
    python main.py

Este archivo NO tiene los algoritmos (esos están en metodos.py),
solo arma el menú, muestra las explicaciones y pide los datos al
usuario para llamar las funciones correspondientes.
"""

import metodos as m


# =====================================================================
# UTILIDADES DE PANTALLA Y ENTRADA DE DATOS
# =====================================================================

def encabezado():
    print("=" * 72)
    print("UNIVERSIDAD DE PANAMÁ".center(72))
    print("FACULTAD DE INFORMÁTICA, ELECTRÓNICA Y COMUNICACIÓN".center(72))
    print("LICENCIATURA EN DESARROLLO WEB".center(72))
    print("PROYECTO SEMESTRAL DE MÉTODO NUMÉRICO".center(72))
    print("REALIZADO POR: MIGUEL ZALDIVAR   8-998-1754".center(72))
    print("=" * 72)


def pausa():
    input("\nPresione ENTER para volver al menú...")


def pedir_float(mensaje):
    while True:
        try:
            return float(input(mensaje))
        except ValueError:
            print("  -> Valor no válido, intente de nuevo.")


def pedir_int(mensaje):
    while True:
        try:
            return int(input(mensaje))
        except ValueError:
            print("  -> Valor no válido, intente de nuevo.")


def pedir_si_no(mensaje):
    return input(mensaje).strip().lower() == "s"


# =====================================================================
# OPCIÓN 1: ERROR ABSOLUTO
# =====================================================================

def opcion_error_absoluto():
    print("\n" + "-" * 72)
    print("ERROR ABSOLUTO".center(72))
    print("-" * 72)
    print("""
Teoría:
  El error absoluto mide qué tan lejos está un valor aproximado (Va)
  de su valor real o exacto (Vr). Se calcula así:

        Ea = | Vr - Va |

  Es la forma más simple de medir un error, pero no dice si ese error
  es "grande" o "pequeño" en proporción al valor real; para eso se usa
  el error relativo.
""")
    if pedir_si_no("¿Desea ver el código de esta función? (s/n): "):
        print("""
    def error_absoluto(valor_real, valor_aprox):
        return abs(valor_real - valor_aprox)
""")

    print("--- Cálculo ---")
    vr = pedir_float("Ingrese el valor real: ")
    va = pedir_float("Ingrese el valor aproximado: ")
    ea = m.error_absoluto(vr, va)
    print(f"\nEa = |{vr} - {va}| = {ea}")
    pausa()


# =====================================================================
# OPCIÓN 2: ERROR RELATIVO
# =====================================================================

def opcion_error_relativo():
    print("\n" + "-" * 72)
    print("ERROR RELATIVO".center(72))
    print("-" * 72)
    print("""
Teoría:
  El error relativo compara el error absoluto contra el valor real,
  para saber qué tan significativo es ese error:

        Er = | Vr - Va | / | Vr |

  Multiplicando por 100 se obtiene el error relativo porcentual (%).
""")
    if pedir_si_no("¿Desea ver el código de esta función? (s/n): "):
        print("""
    def error_relativo(valor_real, valor_aprox):
        return abs(valor_real - valor_aprox) / abs(valor_real)
""")

    print("--- Cálculo ---")
    vr = pedir_float("Ingrese el valor real: ")
    va = pedir_float("Ingrese el valor aproximado: ")
    try:
        er = m.error_relativo(vr, va)
        print(f"\nEr = |{vr} - {va}| / |{vr}| = {er}")
        print(f"Er (%) = {er * 100:.4f} %")
    except ValueError as e:
        print(f"Error: {e}")
    pausa()


# =====================================================================
# OPCIÓN 3: MÉTODO DE BISECCIÓN
# =====================================================================

def opcion_biseccion():
    print("\n" + "-" * 72)
    print("MÉTODO DE BISECCIÓN".center(72))
    print("-" * 72)
    print("""
Teoría:
  Busca una raíz de f(x) = 0 dentro de un intervalo [a, b] donde
  f(a) y f(b) tienen signos opuestos (Teorema de Bolzano: si la
  función es continua y cambia de signo, hay al menos una raíz ahí).

  En cada paso se calcula el punto medio:
        c = (a + b) / 2
  y se reemplaza "a" o "b" por "c", según en qué mitad siga habiendo
  cambio de signo. Se repite hasta que el intervalo (o f(c)) sea
  suficientemente pequeño.
""")
    if pedir_si_no("¿Desea ver el código de esta función? (s/n): "):
        print("""
    def biseccion(expresion, a, b, tol=1e-6, max_iter=100):
        f = crear_funcion(expresion)
        if f(a) * f(b) >= 0:
            raise ValueError("f(a) y f(b) deben tener signos opuestos.")
        for i in range(1, max_iter + 1):
            c = (a + b) / 2
            fc = f(c)
            error = abs(b - a) / 2
            if abs(fc) < tol or error < tol:
                break
            if f(a) * fc < 0:
                b = c
            else:
                a = c
        return c
""")

    print("--- Cálculo ---")
    print("Escriba f(x) usando 'x'. Ej: x**3 - x - 2   |   cos(x) - x   |   log(x) - 1")
    expr = input("f(x) = ")
    a = pedir_float("Extremo izquierdo (a): ")
    b = pedir_float("Extremo derecho (b): ")
    tol = pedir_float("Tolerancia (ej. 0.0001): ")
    max_iter = pedir_int("Máximo de iteraciones (ej. 50): ")

    try:
        raiz, tabla = m.biseccion(expr, a, b, tol, max_iter)
        print(f"\n{'Iter':>4} {'a':>12} {'b':>12} {'c':>12} {'f(c)':>14} {'Error':>12}")
        for fila in tabla:
            i, ai, bi, ci, fci, err = fila
            print(f"{i:>4} {ai:>12.6f} {bi:>12.6f} {ci:>12.6f} {fci:>14.6f} {err:>12.6f}")
        print(f"\nRaíz aproximada: x = {raiz:.6f}")
    except (ValueError, ZeroDivisionError, SyntaxError, NameError) as e:
        print(f"Error: {e}")
    pausa()


# =====================================================================
# OPCIÓN 4: MÉTODO DE NEWTON-RAPHSON
# =====================================================================

def opcion_newton():
    print("\n" + "-" * 72)
    print("MÉTODO DE NEWTON-RAPHSON".center(72))
    print("-" * 72)
    print("""
Teoría:
  Parte de un valor inicial x0 cercano a la raíz y usa la recta
  tangente a la función en ese punto para "saltar" hacia la raíz:

        x_(n+1) = x_n - f(x_n) / f'(x_n)

  Converge muy rápido si el punto inicial es bueno, pero puede
  fallar si f'(x) = 0 o si el punto inicial está lejos de la raíz.
""")
    if pedir_si_no("¿Desea ver el código de esta función? (s/n): "):
        print("""
    def newton_raphson(expresion, x0, tol=1e-6, max_iter=100, derivada_expr=None):
        f = crear_funcion(expresion)
        df = crear_funcion(derivada_expr) if derivada_expr \\
             else (lambda x: derivada_numerica(f, x))
        x_actual = x0
        for i in range(1, max_iter + 1):
            fx = f(x_actual)
            dfx = df(x_actual)
            x_siguiente = x_actual - fx / dfx
            error = abs(x_siguiente - x_actual)
            if error < tol:
                return x_siguiente
            x_actual = x_siguiente
        return x_actual
""")

    print("--- Cálculo ---")
    print("Escriba f(x) usando 'x'. Ej: x**3 - x - 2")
    expr = input("f(x) = ")
    tiene_deriv = pedir_si_no("¿Desea escribir f'(x) usted mismo? (s/n): ")
    deriv_expr = None
    if tiene_deriv:
        deriv_expr = input("f'(x) = ")
    x0 = pedir_float("Valor inicial x0: ")
    tol = pedir_float("Tolerancia (ej. 0.0001): ")
    max_iter = pedir_int("Máximo de iteraciones (ej. 50): ")

    try:
        raiz, tabla = m.newton_raphson(expr, x0, tol, max_iter, deriv_expr)
        print(f"\n{'Iter':>4} {'x_n':>12} {'f(x_n)':>14} {'f_(x_n)':>14} {'x_n+1':>12} {'Error':>12}")
        for fila in tabla:
            i, xn, fxn, dfxn, xn1, err = fila
            print(f"{i:>4} {xn:>12.6f} {fxn:>14.6f} {dfxn:>14.6f} {xn1:>12.6f} {err:>12.6f}")
        print(f"\nRaíz aproximada: x = {raiz:.6f}")
    except (ValueError, ZeroDivisionError, SyntaxError, NameError) as e:
        print(f"Error: {e}")
    pausa()


# =====================================================================
# OPCIÓN 5: MÉTODO DE LA SECANTE
# =====================================================================

def opcion_secante():
    print("\n" + "-" * 72)
    print("MÉTODO DE LA SECANTE".center(72))
    print("-" * 72)
    print("""
Teoría:
  Es parecido a Newton-Raphson, pero en vez de usar la derivada,
  usa dos puntos iniciales (x0, x1) para aproximar la pendiente de
  la recta secante que pasa por esos puntos:

        x_(n+1) = x_n - f(x_n) * (x_n - x_(n-1)) / (f(x_n) - f(x_(n-1)))

  Es útil cuando calcular f'(x) es complicado o no se conoce.
""")
    if pedir_si_no("¿Desea ver el código de esta función? (s/n): "):
        print("""
    def secante(expresion, x0, x1, tol=1e-6, max_iter=100):
        f = crear_funcion(expresion)
        for i in range(1, max_iter + 1):
            f0, f1 = f(x0), f(x1)
            x2 = x1 - f1 * (x1 - x0) / (f1 - f0)
            error = abs(x2 - x1)
            if error < tol:
                return x2
            x0, x1 = x1, x2
        return x1
""")

    print("--- Cálculo ---")
    print("Escriba f(x) usando 'x'. Ej: x**3 - x - 2")
    expr = input("f(x) = ")
    x0 = pedir_float("Valor inicial x0: ")
    x1 = pedir_float("Valor inicial x1: ")
    tol = pedir_float("Tolerancia (ej. 0.0001): ")
    max_iter = pedir_int("Máximo de iteraciones (ej. 50): ")

    try:
        raiz, tabla = m.secante(expr, x0, x1, tol, max_iter)
        print(f"\n{'Iter':>4} {'x0':>10} {'x1':>10} {'f(x0)':>12} {'f(x1)':>12} {'x2':>10} {'Error':>10}")
        for fila in tabla:
            i, a0, a1, fa0, fa1, x2, err = fila
            print(f"{i:>4} {a0:>10.6f} {a1:>10.6f} {fa0:>12.6f} {fa1:>12.6f} {x2:>10.6f} {err:>10.6f}")
        print(f"\nRaíz aproximada: x = {raiz:.6f}")
    except (ValueError, ZeroDivisionError, SyntaxError, NameError) as e:
        print(f"Error: {e}")
    pausa()


# =====================================================================
# ENTRADA DE MATRICES (usada por Gauss y Gauss-Jordan)
# =====================================================================

def pedir_sistema():
    n = pedir_int("¿Cuántas incógnitas/ecuaciones tiene el sistema (n)? ")
    print(f"\nIngrese los coeficientes de las {n} ecuaciones (fila por fila).")
    A = []
    for i in range(n):
        print(f"\nEcuación {i + 1}:")
        fila = []
        for j in range(n):
            val = pedir_float(f"  Coeficiente de x{j + 1}: ")
            fila.append(val)
        A.append(fila)

    b = []
    print("\nAhora ingrese los términos independientes (lado derecho):")
    for i in range(n):
        val = pedir_float(f"  b{i + 1}: ")
        b.append(val)

    return A, b


def imprimir_matriz(M, titulo=""):
    if titulo:
        print(titulo)
    for fila in M:
        print("  [ " + "  ".join(f"{val:>9.4f}" for val in fila) + " ]")


# =====================================================================
# OPCIÓN 6: ELIMINACIÓN GAUSSIANA
# =====================================================================

def opcion_gauss():
    print("\n" + "-" * 72)
    print("ELIMINACIÓN GAUSSIANA".center(72))
    print("-" * 72)
    print("""
Teoría:
  Resuelve un sistema de ecuaciones Ax = b en dos pasos:

  1) Se arma la matriz aumentada [A|b] y, usando operaciones de fila
     (sumar/restar filas multiplicadas por un factor), se eliminan
     los valores debajo de la diagonal principal hasta dejar una
     matriz TRIANGULAR SUPERIOR.

  2) Se resuelve por SUSTITUCIÓN HACIA ATRÁS: se despeja la última
     variable primero, y se va subiendo fila por fila.
""")
    if pedir_si_no("¿Desea ver el código de esta función? (s/n): "):
        print("""
    def eliminacion_gaussiana(A, b):
        n = len(A)
        M = [fila[:] + [b[i]] for i, fila in enumerate(A)]
        for k in range(n):
            for i in range(k + 1, n):
                factor = M[i][k] / M[k][k]
                for j in range(k, n + 1):
                    M[i][j] -= factor * M[k][j]
        x = [0] * n
        for i in range(n - 1, -1, -1):
            suma = sum(M[i][j] * x[j] for j in range(i + 1, n))
            x[i] = (M[i][n] - suma) / M[i][i]
        return x
""")

    print("--- Cálculo ---")
    A, b = pedir_sistema()

    try:
        x, pasos = m.eliminacion_gaussiana(A, b)
        print("\nProceso de eliminación (matriz aumentada [A|b] en cada etapa):")
        for idx, paso in enumerate(pasos):
            imprimir_matriz(paso, f"\nEtapa {idx}:")

        print("\nSolución del sistema:")
        for i, val in enumerate(x):
            print(f"  x{i + 1} = {val:.6f}")
    except (ValueError, ZeroDivisionError) as e:
        print(f"Error: {e}")
    pausa()


# =====================================================================
# OPCIÓN 7: GAUSS-JORDAN
# =====================================================================

def opcion_gauss_jordan():
    print("\n" + "-" * 72)
    print("MÉTODO DE GAUSS-JORDAN".center(72))
    print("-" * 72)
    print("""
Teoría:
  Es una variante de la Eliminación Gaussiana. En vez de detenerse en
  la forma triangular superior, se sigue trabajando con las filas
  hasta convertir la matriz de coeficientes en la MATRIZ IDENTIDAD.

  Ventaja: la solución del sistema queda de una vez en la última
  columna, sin necesidad de hacer sustitución hacia atrás.
""")
    if pedir_si_no("¿Desea ver el código de esta función? (s/n): "):
        print("""
    def gauss_jordan(A, b):
        n = len(A)
        M = [fila[:] + [b[i]] for i, fila in enumerate(A)]
        for k in range(n):
            pivote = M[k][k]
            M[k] = [val / pivote for val in M[k]]
            for i in range(n):
                if i != k:
                    factor = M[i][k]
                    M[i] = [M[i][j] - factor * M[k][j] for j in range(n + 1)]
        x = [M[i][n] for i in range(n)]
        return x
""")

    print("--- Cálculo ---")
    A, b = pedir_sistema()

    try:
        x, pasos = m.gauss_jordan(A, b)
        print("\nProceso de reducción (matriz aumentada [A|b] en cada etapa):")
        for idx, paso in enumerate(pasos):
            imprimir_matriz(paso, f"\nEtapa {idx}:")

        print("\nSolución del sistema:")
        for i, val in enumerate(x):
            print(f"  x{i + 1} = {val:.6f}")
    except (ValueError, ZeroDivisionError) as e:
        print(f"Error: {e}")
    pausa()


# =====================================================================
# MENÚ PRINCIPAL
# =====================================================================

def mostrar_menu():
    print("\n" + "=" * 72)
    print("MENÚ PRINCIPAL".center(72))
    print("=" * 72)
    print(" 1. Error Absoluto")
    print(" 2. Error Relativo")
    print(" 3. Método de Bisección")
    print(" 4. Método de Newton-Raphson")
    print(" 5. Método de la Secante")
    print(" 6. Eliminación Gaussiana")
    print(" 7. Gauss-Jordan")
    print(" 0. Salir")
    print("=" * 72)


def main():
    encabezado()
    while True:
        mostrar_menu()
        opcion = input("Seleccione una opción: ").strip()

        if opcion == "1":
            opcion_error_absoluto()
        elif opcion == "2":
            opcion_error_relativo()
        elif opcion == "3":
            opcion_biseccion()
        elif opcion == "4":
            opcion_newton()
        elif opcion == "5":
            opcion_secante()
        elif opcion == "6":
            opcion_gauss()
        elif opcion == "7":
            opcion_gauss_jordan()
        elif opcion == "0":
            print("\n¡Gracias por usar el programa! Éxitos en tu proyecto, Miguel.")
            break
        else:
            print("\nOpción no válida, intente de nuevo.")


if __name__ == "__main__":
    main()
