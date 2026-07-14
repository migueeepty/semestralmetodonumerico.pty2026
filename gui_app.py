"""
UNIVERSIDAD DE PANAMÁ
FACULTAD DE INFORMÁTICA, ELECTRÓNICA Y COMUNICACIÓN
LICENCIATURA EN DESARROLLO WEB
PROYECTO SEMESTRAL DE MÉTODO NUMÉRICO
Realizado por: Miguel Zaldivar - 8-998-1754

Versión con interfaz gráfica (ventanas y botones), usando tkinter
(viene incluido en Python, no requiere instalar nada).

Cómo ejecutar:
    python gui_app.py

Este archivo NO tiene los algoritmos (esos están en metodos.py),
solo arma las ventanas, botones y tablas de resultados.
"""

import tkinter as tk
from tkinter import ttk, messagebox

import metodos as m

COLOR_HEADER = "#0b3d91"
COLOR_HEADER_TXT = "white"
COLOR_BTN = "#1565c0"
FUENTE_TITULO = ("Arial", 13, "bold")
FUENTE_NORMAL = ("Arial", 10)


# =====================================================================
# VENTANA PRINCIPAL (MENÚ)
# =====================================================================

class VentanaPrincipal(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Proyecto Semestral - Método Numérico")
        self.geometry("640x560")
        self.resizable(False, False)
        self._construir_encabezado()
        self._construir_menu()

    def _construir_encabezado(self):
        frame = tk.Frame(self, bg=COLOR_HEADER)
        frame.pack(fill="x")
        textos = [
            ("UNIVERSIDAD DE PANAMÁ", ("Arial", 14, "bold")),
            ("FACULTAD DE INFORMÁTICA, ELECTRÓNICA Y COMUNICACIÓN", ("Arial", 10, "bold")),
            ("LICENCIATURA EN DESARROLLO WEB", ("Arial", 10)),
            ("PROYECTO SEMESTRAL DE MÉTODO NUMÉRICO", ("Arial", 11, "bold")),
            ("Realizado por: Miguel Zaldivar - 8-998-1754", ("Arial", 9)),
        ]
        for texto, fuente in textos:
            tk.Label(frame, text=texto, bg=COLOR_HEADER, fg=COLOR_HEADER_TXT,
                     font=fuente, wraplength=620, justify="center").pack(pady=2)
        tk.Frame(frame, bg=COLOR_HEADER, height=6).pack()

    def _construir_menu(self):
        tk.Label(self, text="Seleccione un método haciendo clic en el botón:",
                 font=FUENTE_TITULO).pack(pady=(18, 10))

        opciones = [
            ("1. Error Absoluto", VentanaErrorAbsoluto),
            ("2. Error Relativo", VentanaErrorRelativo),
            ("3. Método de Bisección", VentanaBiseccion),
            ("4. Método de Newton-Raphson", VentanaNewton),
            ("5. Método de la Secante", VentanaSecante),
            ("6. Eliminación Gaussiana", VentanaGauss),
            ("7. Gauss-Jordan", VentanaGaussJordan),
        ]

        for texto, clase in opciones:
            tk.Button(
                self, text=texto, font=("Arial", 11), width=42, height=1,
                bg=COLOR_BTN, fg="white", activebackground="#0d47a1",
                command=lambda c=clase: c(self)
            ).pack(pady=5)

        tk.Button(
            self, text="Salir", font=("Arial", 11, "bold"), width=42,
            bg="#b00020", fg="white", command=self.destroy
        ).pack(pady=(18, 10))


# =====================================================================
# VENTANA BASE (plantilla común para todos los métodos)
# =====================================================================

class VentanaBase(tk.Toplevel):
    def __init__(self, master, titulo, explicacion, codigo):
        super().__init__(master)
        self.title(titulo)
        self.geometry("760x620")
        self.codigo = codigo

        tk.Label(self, text=titulo, font=FUENTE_TITULO).pack(pady=8)

        txt = tk.Text(self, height=8, wrap="word", bg="#f0f0f0", font=FUENTE_NORMAL)
        txt.insert("1.0", explicacion)
        txt.configure(state="disabled")
        txt.pack(fill="x", padx=12, pady=5)

        tk.Button(self, text="Ver código en Python", command=self._mostrar_codigo,
                  bg="#455a64", fg="white").pack(pady=4)

        # ---- selector de cifras significativas ----
        frame_cifras = tk.Frame(self)
        frame_cifras.pack(pady=6)
        tk.Label(frame_cifras, text="Cifras significativas para mostrar resultados:",
                 font=FUENTE_NORMAL).pack(side="left", padx=(0, 8))
        self.cifras_var = tk.IntVar(value=4)
        tk.Radiobutton(frame_cifras, text="3", variable=self.cifras_var, value=3).pack(side="left")
        tk.Radiobutton(frame_cifras, text="4", variable=self.cifras_var, value=4).pack(side="left")

        # ---- zona de datos de entrada (la llena cada subclase) ----
        self.frame_inputs = tk.LabelFrame(self, text="Datos de entrada", font=FUENTE_NORMAL)
        self.frame_inputs.pack(fill="x", padx=12, pady=8)

        # ---- zona de resultados (la llena cada subclase) ----
        self.frame_resultado = tk.Frame(self)
        self.frame_resultado.pack(fill="both", expand=True, padx=12, pady=8)

    def _mostrar_codigo(self):
        top = tk.Toplevel(self)
        top.title("Código en Python")
        txt = tk.Text(top, width=95, height=32, font=("Courier New", 10))
        txt.insert("1.0", self.codigo)
        txt.pack(padx=8, pady=8)

    def limpiar_resultado(self):
        for w in self.frame_resultado.winfo_children():
            w.destroy()

    def fmt(self, x):
        """Formatea un número con la cantidad de cifras significativas elegida."""
        return m.formato_cifras_significativas(x, self.cifras_var.get())

    def campo_entrada(self, etiqueta, fila, ancho=20, valor_defecto=""):
        """Crea un Label + Entry dentro de frame_inputs y devuelve el Entry."""
        tk.Label(self.frame_inputs, text=etiqueta, font=FUENTE_NORMAL).grid(
            row=fila, column=0, sticky="w", padx=8, pady=4)
        entry = tk.Entry(self.frame_inputs, width=ancho)
        entry.insert(0, valor_defecto)
        entry.grid(row=fila, column=1, sticky="w", padx=8, pady=4)
        return entry


# =====================================================================
# 1. ERROR ABSOLUTO
# =====================================================================

class VentanaErrorAbsoluto(VentanaBase):
    EXPLICACION = (
        "El error absoluto mide qué tan lejos está un valor aproximado (Va) "
        "de su valor real o exacto (Vr):\n\n"
        "        Ea = | Vr - Va |\n\n"
        "Es la forma más simple de medir un error, pero no indica qué tan "
        "grande es en proporción al valor real."
    )
    CODIGO = (
        "def error_absoluto(valor_real, valor_aprox):\n"
        "    return abs(valor_real - valor_aprox)\n"
    )

    def __init__(self, master):
        super().__init__(master, "Error Absoluto", self.EXPLICACION, self.CODIGO)
        self.e_vr = self.campo_entrada("Valor real (Vr):", 0)
        self.e_va = self.campo_entrada("Valor aproximado (Va):", 1)
        tk.Button(self.frame_inputs, text="Calcular", bg="#2e7d32", fg="white",
                  command=self.calcular).grid(row=2, column=0, columnspan=2, pady=8)

    def calcular(self):
        self.limpiar_resultado()
        try:
            vr = float(self.e_vr.get())
            va = float(self.e_va.get())
            ea = m.error_absoluto(vr, va)
            tk.Label(self.frame_resultado,
                     text=f"Ea = |{self.fmt(vr)} - {self.fmt(va)}| = {self.fmt(ea)}",
                     font=("Arial", 12, "bold")).pack(pady=20)
        except ValueError:
            messagebox.showerror("Error", "Ingrese valores numéricos válidos.")


# =====================================================================
# 2. ERROR RELATIVO
# =====================================================================

class VentanaErrorRelativo(VentanaBase):
    EXPLICACION = (
        "El error relativo compara el error absoluto contra el valor real, "
        "para saber qué tan significativo es:\n\n"
        "        Er = | Vr - Va | / | Vr |\n\n"
        "Multiplicado por 100 se obtiene el error relativo porcentual (%)."
    )
    CODIGO = (
        "def error_relativo(valor_real, valor_aprox):\n"
        "    return abs(valor_real - valor_aprox) / abs(valor_real)\n"
    )

    def __init__(self, master):
        super().__init__(master, "Error Relativo", self.EXPLICACION, self.CODIGO)
        self.e_vr = self.campo_entrada("Valor real (Vr):", 0)
        self.e_va = self.campo_entrada("Valor aproximado (Va):", 1)
        tk.Button(self.frame_inputs, text="Calcular", bg="#2e7d32", fg="white",
                  command=self.calcular).grid(row=2, column=0, columnspan=2, pady=8)

    def calcular(self):
        self.limpiar_resultado()
        try:
            vr = float(self.e_vr.get())
            va = float(self.e_va.get())
            er = m.error_relativo(vr, va)
            tk.Label(self.frame_resultado,
                     text=f"Er = {self.fmt(er)}   (equivale a {self.fmt(er*100)} %)",
                     font=("Arial", 12, "bold")).pack(pady=20)
        except (ValueError, ZeroDivisionError) as e:
            messagebox.showerror("Error", str(e) or "Ingrese valores numéricos válidos.")


# =====================================================================
# TABLA GENÉRICA (Treeview) para iteraciones
# =====================================================================

def crear_tabla(parent, columnas):
    tree = ttk.Treeview(parent, columns=columnas, show="headings", height=12)
    for col in columnas:
        tree.heading(col, text=col)
        tree.column(col, width=110, anchor="center")
    tree.pack(fill="both", expand=True, side="left")
    scroll = ttk.Scrollbar(parent, orient="vertical", command=tree.yview)
    tree.configure(yscroll=scroll.set)
    scroll.pack(side="right", fill="y")
    return tree


# =====================================================================
# 3. MÉTODO DE BISECCIÓN
# =====================================================================

class VentanaBiseccion(VentanaBase):
    EXPLICACION = (
        "Busca una raíz de f(x) = 0 en un intervalo [a, b] donde f(a) y f(b) "
        "tienen signos opuestos (Teorema de Bolzano).\n\n"
        "En cada paso se calcula el punto medio c = (a + b) / 2 y se decide "
        "en cuál mitad del intervalo sigue habiendo cambio de signo. Se repite "
        "hasta que el error sea suficientemente pequeño."
    )
    CODIGO = (
        "def biseccion(expresion, a, b, tol=1e-6, max_iter=100):\n"
        "    f = crear_funcion(expresion)\n"
        "    if f(a) * f(b) >= 0:\n"
        "        raise ValueError('f(a) y f(b) deben tener signos opuestos.')\n"
        "    for i in range(1, max_iter + 1):\n"
        "        c = (a + b) / 2\n"
        "        fc = f(c)\n"
        "        error = abs(b - a) / 2\n"
        "        if abs(fc) < tol or error < tol:\n"
        "            break\n"
        "        if f(a) * fc < 0:\n"
        "            b = c\n"
        "        else:\n"
        "            a = c\n"
        "    return c\n"
    )

    def __init__(self, master):
        super().__init__(master, "Método de Bisección", self.EXPLICACION, self.CODIGO)
        self.e_fx = self.campo_entrada("f(x) =  (ej: x**3 - x - 2)", 0, ancho=30)
        self.e_a = self.campo_entrada("a (extremo izquierdo):", 1)
        self.e_b = self.campo_entrada("b (extremo derecho):", 2)
        self.e_tol = self.campo_entrada("Tolerancia:", 3, valor_defecto="0.0001")
        self.e_iter = self.campo_entrada("Máx. iteraciones:", 4, valor_defecto="50")
        tk.Button(self.frame_inputs, text="Calcular", bg="#2e7d32", fg="white",
                  command=self.calcular).grid(row=5, column=0, columnspan=2, pady=8)

    def calcular(self):
        self.limpiar_resultado()
        try:
            expr = self.e_fx.get()
            a = float(self.e_a.get())
            b = float(self.e_b.get())
            tol = float(self.e_tol.get())
            max_iter = int(self.e_iter.get())

            raiz, tabla = m.biseccion(expr, a, b, tol, max_iter)

            tree = crear_tabla(self.frame_resultado,
                                ["Iter", "a", "b", "c", "f(c)", "Error"])
            for fila in tabla:
                i, ai, bi, ci, fci, err = fila
                tree.insert("", "end", values=(i, self.fmt(ai), self.fmt(bi),
                                                self.fmt(ci), self.fmt(fci), self.fmt(err)))

            tk.Label(self, text=f"Raíz aproximada: x = {self.fmt(raiz)}",
                     font=("Arial", 12, "bold"), fg="#1b5e20").pack(pady=6)
        except Exception as e:
            messagebox.showerror("Error", str(e))


# =====================================================================
# 4. MÉTODO DE NEWTON-RAPHSON
# =====================================================================

class VentanaNewton(VentanaBase):
    EXPLICACION = (
        "Parte de un valor inicial x0 cercano a la raíz y usa la recta "
        "tangente a la función en ese punto:\n\n"
        "        x(n+1) = x(n) - f(x(n)) / f'(x(n))\n\n"
        "Converge muy rápido si el punto inicial es bueno. Si no escribe "
        "f'(x), el programa la aproxima numéricamente."
    )
    CODIGO = (
        "def newton_raphson(expresion, x0, tol=1e-6, max_iter=100, derivada_expr=None):\n"
        "    f = crear_funcion(expresion)\n"
        "    df = crear_funcion(derivada_expr) if derivada_expr \\\n"
        "         else (lambda x: derivada_numerica(f, x))\n"
        "    x_actual = x0\n"
        "    for i in range(1, max_iter + 1):\n"
        "        fx = f(x_actual)\n"
        "        dfx = df(x_actual)\n"
        "        x_siguiente = x_actual - fx / dfx\n"
        "        error = abs(x_siguiente - x_actual)\n"
        "        if error < tol:\n"
        "            return x_siguiente\n"
        "        x_actual = x_siguiente\n"
        "    return x_actual\n"
    )

    def __init__(self, master):
        super().__init__(master, "Método de Newton-Raphson", self.EXPLICACION, self.CODIGO)
        self.e_fx = self.campo_entrada("f(x) =  (ej: x**3 - x - 2)", 0, ancho=30)
        self.e_dfx = self.campo_entrada("f'(x) =  (opcional, dejar vacío)", 1, ancho=30)
        self.e_x0 = self.campo_entrada("Valor inicial x0:", 2)
        self.e_tol = self.campo_entrada("Tolerancia:", 3, valor_defecto="0.0001")
        self.e_iter = self.campo_entrada("Máx. iteraciones:", 4, valor_defecto="50")
        tk.Button(self.frame_inputs, text="Calcular", bg="#2e7d32", fg="white",
                  command=self.calcular).grid(row=5, column=0, columnspan=2, pady=8)

    def calcular(self):
        self.limpiar_resultado()
        try:
            expr = self.e_fx.get()
            dexpr = self.e_dfx.get().strip() or None
            x0 = float(self.e_x0.get())
            tol = float(self.e_tol.get())
            max_iter = int(self.e_iter.get())

            raiz, tabla = m.newton_raphson(expr, x0, tol, max_iter, dexpr)

            tree = crear_tabla(self.frame_resultado,
                                ["Iter", "x_n", "f(x_n)", "f'(x_n)", "x_n+1", "Error"])
            for fila in tabla:
                i, xn, fxn, dfxn, xn1, err = fila
                tree.insert("", "end", values=(i, self.fmt(xn), self.fmt(fxn),
                                                self.fmt(dfxn), self.fmt(xn1), self.fmt(err)))

            tk.Label(self, text=f"Raíz aproximada: x = {self.fmt(raiz)}",
                     font=("Arial", 12, "bold"), fg="#1b5e20").pack(pady=6)
        except Exception as e:
            messagebox.showerror("Error", str(e))


# =====================================================================
# 5. MÉTODO DE LA SECANTE
# =====================================================================

class VentanaSecante(VentanaBase):
    EXPLICACION = (
        "Parecido a Newton-Raphson, pero en vez de usar la derivada, usa "
        "dos puntos iniciales (x0, x1) y la recta secante entre ellos:\n\n"
        "  x(n+1) = x(n) - f(x(n))*(x(n)-x(n-1)) / (f(x(n))-f(x(n-1)))\n\n"
        "Es útil cuando calcular f'(x) es complicado o no se conoce."
    )
    CODIGO = (
        "def secante(expresion, x0, x1, tol=1e-6, max_iter=100):\n"
        "    f = crear_funcion(expresion)\n"
        "    for i in range(1, max_iter + 1):\n"
        "        f0, f1 = f(x0), f(x1)\n"
        "        x2 = x1 - f1 * (x1 - x0) / (f1 - f0)\n"
        "        error = abs(x2 - x1)\n"
        "        if error < tol:\n"
        "            return x2\n"
        "        x0, x1 = x1, x2\n"
        "    return x1\n"
    )

    def __init__(self, master):
        super().__init__(master, "Método de la Secante", self.EXPLICACION, self.CODIGO)
        self.e_fx = self.campo_entrada("f(x) =  (ej: x**3 - x - 2)", 0, ancho=30)
        self.e_x0 = self.campo_entrada("Valor inicial x0:", 1)
        self.e_x1 = self.campo_entrada("Valor inicial x1:", 2)
        self.e_tol = self.campo_entrada("Tolerancia:", 3, valor_defecto="0.0001")
        self.e_iter = self.campo_entrada("Máx. iteraciones:", 4, valor_defecto="50")
        tk.Button(self.frame_inputs, text="Calcular", bg="#2e7d32", fg="white",
                  command=self.calcular).grid(row=5, column=0, columnspan=2, pady=8)

    def calcular(self):
        self.limpiar_resultado()
        try:
            expr = self.e_fx.get()
            x0 = float(self.e_x0.get())
            x1 = float(self.e_x1.get())
            tol = float(self.e_tol.get())
            max_iter = int(self.e_iter.get())

            raiz, tabla = m.secante(expr, x0, x1, tol, max_iter)

            tree = crear_tabla(self.frame_resultado,
                                ["Iter", "x0", "x1", "f(x0)", "f(x1)", "x2", "Error"])
            for fila in tabla:
                i, a0, a1, fa0, fa1, x2, err = fila
                tree.insert("", "end", values=(i, self.fmt(a0), self.fmt(a1),
                                                self.fmt(fa0), self.fmt(fa1),
                                                self.fmt(x2), self.fmt(err)))

            tk.Label(self, text=f"Raíz aproximada: x = {self.fmt(raiz)}",
                     font=("Arial", 12, "bold"), fg="#1b5e20").pack(pady=6)
        except Exception as e:
            messagebox.showerror("Error", str(e))


# =====================================================================
# ENTRADA DE MATRICES (para Gauss y Gauss-Jordan)
# =====================================================================

class VentanaSistema(VentanaBase):
    """Clase base común para Eliminación Gaussiana y Gauss-Jordan,
    ya que ambas necesitan pedir una matriz A y un vector b."""

    def __init__(self, master, titulo, explicacion, codigo):
        super().__init__(master, titulo, explicacion, codigo)

        tk.Label(self.frame_inputs, text="Número de incógnitas (n):",
                 font=FUENTE_NORMAL).grid(row=0, column=0, sticky="w", padx=8, pady=4)
        self.n_var = tk.IntVar(value=3)
        spin = tk.Spinbox(self.frame_inputs, from_=2, to=6, textvariable=self.n_var,
                           width=5, command=self._generar_grid)
        spin.grid(row=0, column=1, sticky="w", padx=8, pady=4)

        tk.Button(self.frame_inputs, text="Generar tabla de coeficientes",
                  command=self._generar_grid, bg="#455a64", fg="white").grid(
            row=0, column=2, padx=8, pady=4)

        self.frame_matriz = tk.Frame(self.frame_inputs)
        self.frame_matriz.grid(row=1, column=0, columnspan=3, pady=8)

        self.entradas_A = []
        self.entradas_b = []
        self._generar_grid()

        tk.Button(self.frame_inputs, text="Calcular", bg="#2e7d32", fg="white",
                  command=self.calcular).grid(row=2, column=0, columnspan=3, pady=8)

    def _generar_grid(self):
        for w in self.frame_matriz.winfo_children():
            w.destroy()
        n = self.n_var.get()
        self.entradas_A = []
        self.entradas_b = []

        tk.Label(self.frame_matriz, text="Sistema Ax = b:", font=FUENTE_NORMAL).grid(
            row=0, column=0, columnspan=n + 2, pady=(0, 6))

        for i in range(n):
            fila_entries = []
            for j in range(n):
                e = tk.Entry(self.frame_matriz, width=6)
                e.insert(0, "0")
                e.grid(row=i + 1, column=j, padx=2, pady=2)
                fila_entries.append(e)
            tk.Label(self.frame_matriz, text="  |  ").grid(row=i + 1, column=n)
            eb = tk.Entry(self.frame_matriz, width=6)
            eb.insert(0, "0")
            eb.grid(row=i + 1, column=n + 1, padx=2, pady=2)
            self.entradas_A.append(fila_entries)
            self.entradas_b.append(eb)

    def leer_sistema(self):
        A = [[float(e.get()) for e in fila] for fila in self.entradas_A]
        b = [float(e.get()) for e in self.entradas_b]
        return A, b

    def mostrar_pasos(self, pasos):
        contenedor = tk.Frame(self.frame_resultado)
        contenedor.pack(fill="both", expand=True)

        texto = tk.Text(contenedor, wrap="none", font=("Courier New", 10))
        texto.pack(fill="both", expand=True, side="left")
        scroll = ttk.Scrollbar(contenedor, orient="vertical", command=texto.yview)
        texto.configure(yscroll=scroll.set)
        scroll.pack(side="right", fill="y")

        for idx, paso in enumerate(pasos):
            texto.insert("end", f"--- Etapa {idx} ---\n")
            for fila in paso:
                texto.insert("end", "  [ " + "  ".join(self.fmt(v) for v in fila) + " ]\n")
            texto.insert("end", "\n")
        texto.configure(state="disabled")


# =====================================================================
# 6. ELIMINACIÓN GAUSSIANA
# =====================================================================

class VentanaGauss(VentanaSistema):
    EXPLICACION = (
        "Resuelve un sistema Ax = b en dos pasos:\n\n"
        "1) Se arma la matriz aumentada [A|b] y con operaciones de fila se "
        "eliminan los valores debajo de la diagonal, hasta dejar una matriz "
        "TRIANGULAR SUPERIOR.\n\n"
        "2) Se resuelve por SUSTITUCIÓN HACIA ATRÁS: se despeja la última "
        "variable primero y se sube fila por fila."
    )
    CODIGO = (
        "def eliminacion_gaussiana(A, b):\n"
        "    n = len(A)\n"
        "    M = [fila[:] + [b[i]] for i, fila in enumerate(A)]\n"
        "    for k in range(n):\n"
        "        for i in range(k + 1, n):\n"
        "            factor = M[i][k] / M[k][k]\n"
        "            for j in range(k, n + 1):\n"
        "                M[i][j] -= factor * M[k][j]\n"
        "    x = [0] * n\n"
        "    for i in range(n - 1, -1, -1):\n"
        "        suma = sum(M[i][j] * x[j] for j in range(i + 1, n))\n"
        "        x[i] = (M[i][n] - suma) / M[i][i]\n"
        "    return x\n"
    )

    def __init__(self, master):
        super().__init__(master, "Eliminación Gaussiana", self.EXPLICACION, self.CODIGO)

    def calcular(self):
        self.limpiar_resultado()
        try:
            A, b = self.leer_sistema()
            x, pasos = m.eliminacion_gaussiana(A, b)
            self.mostrar_pasos(pasos)
            texto_sol = "  ".join(f"x{i+1} = {self.fmt(v)}" for i, v in enumerate(x))
            tk.Label(self, text=f"Solución: {texto_sol}",
                     font=("Arial", 12, "bold"), fg="#1b5e20").pack(pady=6)
        except Exception as e:
            messagebox.showerror("Error", str(e))


# =====================================================================
# 7. GAUSS-JORDAN
# =====================================================================

class VentanaGaussJordan(VentanaSistema):
    EXPLICACION = (
        "Es una variante de la Eliminación Gaussiana. En vez de detenerse en "
        "la forma triangular superior, se sigue reduciendo la matriz hasta "
        "obtener la MATRIZ IDENTIDAD.\n\n"
        "Ventaja: la solución queda directamente en la última columna, sin "
        "necesidad de hacer sustitución hacia atrás."
    )
    CODIGO = (
        "def gauss_jordan(A, b):\n"
        "    n = len(A)\n"
        "    M = [fila[:] + [b[i]] for i, fila in enumerate(A)]\n"
        "    for k in range(n):\n"
        "        pivote = M[k][k]\n"
        "        M[k] = [val / pivote for val in M[k]]\n"
        "        for i in range(n):\n"
        "            if i != k:\n"
        "                factor = M[i][k]\n"
        "                M[i] = [M[i][j] - factor * M[k][j] for j in range(n + 1)]\n"
        "    x = [M[i][n] for i in range(n)]\n"
        "    return x\n"
    )

    def __init__(self, master):
        super().__init__(master, "Gauss-Jordan", self.EXPLICACION, self.CODIGO)

    def calcular(self):
        self.limpiar_resultado()
        try:
            A, b = self.leer_sistema()
            x, pasos = m.gauss_jordan(A, b)
            self.mostrar_pasos(pasos)
            texto_sol = "  ".join(f"x{i+1} = {self.fmt(v)}" for i, v in enumerate(x))
            tk.Label(self, text=f"Solución: {texto_sol}",
                     font=("Arial", 12, "bold"), fg="#1b5e20").pack(pady=6)
        except Exception as e:
            messagebox.showerror("Error", str(e))


# =====================================================================
# PUNTO DE ENTRADA
# =====================================================================

if __name__ == "__main__":
    app = VentanaPrincipal()
    app.mainloop()
