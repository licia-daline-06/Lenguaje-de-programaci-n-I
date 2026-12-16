import os
import tkinter as tk
from tkinter import filedialog, messagebox, simpledialog, ttk

ARCHIVO = "notas.txt"
DATOS_INICIALES = [
    "Licia 20",
    "Juan Carlos 19",
    "Leo Fabian 15",
]

PALETA = {
    "fondo": "#FFF0F6",
    "cabecera": "#FF80AB",
    "cabecera_oscuro": "#D81B60",
    "tarjeta": "#FFFFFF",
    "borde": "#F48FB1",
    "texto": "#4A154B",
    "texto_suave": "#8E24AA",
    "btn_rosa": "#FF5C8A",
    "btn_lila": "#B388EB",
    "btn_menta": "#F06292",
    "btn_coral": "#FF8A65",
    "btn_borrador": "#EC407A",
    "btn_pdf": "#9C6ADE",
    "fila_par": "#FFE4EC",
    "fila_impar": "#FFF8FB",
    "tortuga_caparazon": "#80CBC4",
    "tortuga_caparazon_claro": "#E1BEE7",
    "tortuga_piel": "#A5D6A7",
    "tortuga_borde": "#4DB6AC",
    "tortuga_ojo": "#3E2723",
}

SPRITE_TORTUGA_A = [
    "....BBBBBB....",
    "...BCCCCCCB...",
    "..BCLLLLLLCB..",
    ".BCCCCCCCCCCBB",
    "BBCCCCCCCCCCPOBB",
    "BCCCCCCCCCCPRPPB",
    "BBBBBBBBBBBBBBBB",
    "..PP......PP..",
    ".PP........PP.",
    "BB..........BB",
    "..............",
]

SPRITE_TORTUGA_B = [
    "..............",
    "....BBBBBB....",
    "...BCCCCCCB...",
    "..BCLLLLLLCB..",
    ".BCCCCCCCCCCBB",
    "BBCCCCCCCCCCPOBB",
    "BCCCCCCCCCCPRPPB",
    "BBBBBBBBBBBBBBBB",
    "...PP....PP...",
    "....PP..PP....",
    "....BB..BB....",
]

COLORES_PIXEL = {
    "B": PALETA["tortuga_borde"],
    "C": PALETA["tortuga_caparazon"],
    "L": PALETA["tortuga_caparazon_claro"],
    "P": PALETA["tortuga_piel"],
    "O": PALETA["tortuga_ojo"],
    "R": "#F8BBD0",
}


def _escapar_pdf(texto: str) -> str:
    limpio = texto.replace("\\", "\\\\").replace("(", "\\(").replace(")", "\\)")
    return "".join(ch if 32 <= ord(ch) <= 126 else "?" for ch in limpio)


def generar_pdf_tabla(ruta_pdf: str, filas: list[tuple[int, str, str]]):
    lineas_pdf = [
        "BT",
        "/F1 16 Tf",
        "50 750 Td",
        "(CUADERNITO DE NOTAS - REGISTROS) Tj",
        "0 -26 Td",
        "/F1 11 Tf",
        "(LINEA        NOMBRE                                      EDAD) Tj",
        "0 -14 Td",
        "(--------------------------------------------------------------------) Tj",
    ]

    for idx, nombre, edad in filas:
        nom_corto = nombre[:34].ljust(36)
        ed_str = str(edad).rjust(4)
        texto_fila = f"{str(idx).ljust(12)} {nom_corto} {ed_str}"
        lineas_pdf.append("0 -18 Td")
        lineas_pdf.append(f"({_escapar_pdf(texto_fila)}) Tj")

    lineas_pdf.append("ET")
    stream_contenido = "\n".join(lineas_pdf).encode("latin-1", errors="replace")

    objetos = [
        b"1 0 obj\n<< /Type /Catalog /Pages 2 0 R >>\nendobj\n",
        b"2 0 obj\n<< /Type /Pages /Kids [3 0 R] /Count 1 >>\nendobj\n",
        (
            b"3 0 obj\n<< /Type /Page /Parent 2 0 R "
            b"/MediaBox [0 0 612 792] "
            b"/Resources << /Font << /F1 4 0 R >> >> "
            b"/Contents 5 0 R >>\nendobj\n"
        ),
        b"4 0 obj\n<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica >>\nendobj\n",
        (
            f"5 0 obj\n<< /Length {len(stream_contenido)} >>\nstream\n".encode("latin-1")
            + stream_contenido
            + b"\nendstream\nendobj\n"
        ),
    ]

    pdf = bytearray(b"%PDF-1.4\n")
    offsets = [0]

    for obj in objetos:
        offsets.append(len(pdf))
        pdf.extend(obj)

    inicio_xref = len(pdf)
    pdf.extend(f"xref\n0 {len(offsets)}\n".encode("latin-1"))
    pdf.extend(b"0000000000 65535 f \n")
    for off in offsets[1:]:
        pdf.extend(f"{off:010d} 00000 n \n".encode("latin-1"))

    pdf.extend(
        (
            f"trailer\n<< /Size {len(offsets)} /Root 1 0 R >>\n"
            f"startxref\n{inicio_xref}\n%%EOF\n"
        ).encode("latin-1")
    )

    with open(ruta_pdf, "wb") as f:
        f.write(pdf)


class GestorNotasTortugaApp:
    def __init__(self, root: tk.Tk):
        self.root = root
        self.root.title("Cuadernito de Notas - Tortuguita Pastel")
        self.root.geometry("920x610")
        self.root.minsize(820, 540)
        self.root.configure(bg=PALETA["fondo"])

        self.tortuga_x = 20.0
        self.direccion = 1
        self.paso_anim = 0
        self.burbujas = []

        self._configurar_estilos()
        self._construir_interfaz()
        self._cargar_en_tabla()
        self._bucle_constante()

    def _configurar_estilos(self):
        estilo = ttk.Style()
        estilo.theme_use("clam")

        estilo.configure(
            "Notas.Treeview",
            background=PALETA["tarjeta"],
            foreground=PALETA["texto"],
            fieldbackground=PALETA["tarjeta"],
            rowheight=30,
            font=("Comic Sans MS", 10),
            bordercolor=PALETA["borde"],
            borderwidth=1,
        )
        estilo.configure(
            "Notas.Treeview.Heading",
            background=PALETA["cabecera"],
            foreground="#FFFFFF",
            font=("Comic Sans MS", 11, "bold"),
            relief="flat",
        )
        estilo.map(
            "Notas.Treeview.Heading",
            background=[("active", PALETA["cabecera_oscuro"])],
        )
        estilo.map(
            "Notas.Treeview",
            background=[("selected", "#F8BBD0")],
            foreground=[("selected", PALETA["texto"])],
        )

    def _construir_interfaz(self):
        self.canvas_fondo = tk.Canvas(
            self.root,
            bg=PALETA["fondo"],
            highlightthickness=0,
        )
        self.canvas_fondo.place(relx=0, rely=0, relwidth=1, relheight=1)

        for idx, (bx, by, r, color) in enumerate([
            (75, 95, 22, "#FCE4EC"),
            (830, 120, 28, "#F3E5F5"),
            (130, 515, 26, "#E8F5E9"),
            (780, 495, 20, "#FCE4EC"),
            (450, 540, 16, "#E1BEE7"),
        ]):
            ov = self.canvas_fondo.create_oval(
                bx - r, by - r, bx + r, by + r, fill=color, outline=""
            )
            self.burbujas.append((ov, idx))

        marco_titulo = tk.Frame(
            self.root,
            bg=PALETA["cabecera"],
            highlightbackground=PALETA["cabecera_oscuro"],
            highlightthickness=2,
        )
        marco_titulo.pack(fill="x", padx=20, pady=(14, 8))

        tk.Label(
            marco_titulo,
            text="MI CUADERNITO DE NOTAS",
            bg=PALETA["cabecera"],
            fg="#FFFFFF",
            font=("Comic Sans MS", 18, "bold"),
            pady=8,
        ).pack()

        tk.Label(
            marco_titulo,
            text="Escribe, lee, agrega, modifica, borra y exporta a PDF",
            bg=PALETA["cabecera"],
            fg="#FFF0F6",
            font=("Comic Sans MS", 10),
            pady=2,
        ).pack(pady=(0, 8))

        marco_botones = tk.Frame(self.root, bg=PALETA["fondo"])
        marco_botones.pack(fill="x", padx=20, pady=6)

        botones_info = [
            ("1. Escribir", PALETA["btn_rosa"], self.escribir_iniciales),
            ("2. Leer Tabla", PALETA["btn_lila"], self.leer_tabla),
            ("3. Agregar", PALETA["btn_menta"], self.agregar_registro),
            ("4. Modificar", PALETA["btn_coral"], self.modificar_registro),
            ("5. Borrar", PALETA["btn_borrador"], self.borrar_registro),
            ("6. Exportar PDF", PALETA["btn_pdf"], self.exportar_pdf),
        ]

        for texto, color, comando in botones_info:
            btn = tk.Button(
                marco_botones,
                text=texto,
                bg=color,
                fg="#FFFFFF",
                activebackground=PALETA["cabecera_oscuro"],
                activeforeground="#FFFFFF",
                font=("Comic Sans MS", 10, "bold"),
                relief="raised",
                bd=3,
                cursor="hand2",
                padx=8,
                pady=7,
                command=comando,
            )
            btn.pack(side="left", expand=True, fill="x", padx=3)

        marco_tabla = tk.Frame(
            self.root,
            bg=PALETA["tarjeta"],
            highlightbackground=PALETA["borde"],
            highlightthickness=2,
            padx=10,
            pady=10,
        )
        marco_tabla.pack(fill="both", expand=True, padx=20, pady=8)

        columnas = ("linea", "nombre", "edad")
        self.tabla = ttk.Treeview(
            marco_tabla,
            columns=columnas,
            show="headings",
            style="Notas.Treeview",
            selectmode="browse",
        )
        self.tabla.heading("linea", text="LINEA")
        self.tabla.heading("nombre", text="NOMBRE")
        self.tabla.heading("edad", text="EDAD")

        self.tabla.column("linea", width=110, anchor="center")
        self.tabla.column("nombre", width=500, anchor="w")
        self.tabla.column("edad", width=140, anchor="center")

        self.tabla.tag_configure("par", background=PALETA["fila_par"])
        self.tabla.tag_configure("impar", background=PALETA["fila_impar"])

        scroll = ttk.Scrollbar(marco_tabla, orient="vertical", command=self.tabla.yview)
        self.tabla.configure(yscrollcommand=scroll.set)

        self.tabla.pack(side="left", fill="both", expand=True)
        scroll.pack(side="right", fill="y")

        self.marco_estado = tk.Frame(
            self.root,
            bg=PALETA["tarjeta"],
            highlightbackground=PALETA["borde"],
            highlightthickness=2,
        )
        self.marco_estado.pack(fill="x", padx=20, pady=(0, 14))

        self.lbl_estado = tk.Label(
            self.marco_estado,
            text="Tortuguita pastel en movimiento!",
            bg=PALETA["tarjeta"],
            fg=PALETA["texto_suave"],
            font=("Comic Sans MS", 10, "bold"),
            anchor="w",
            padx=12,
        )
        self.lbl_estado.pack(side="left", fill="x", expand=True)

        self.canvas_tortuga = tk.Canvas(
            self.marco_estado,
            height=64,
            bg="#FFF8FB",
            highlightthickness=0,
        )
        self.canvas_tortuga.pack(side="right", fill="x", expand=True, padx=(4, 8), pady=4)

    def _dibujar_tortuga_pixel(self, x: float, y: float, paso: int, dir_x: int):
        c = self.canvas_tortuga
        c.delete("all")

        ancho = max(c.winfo_width(), 340)
        for px in range(12, ancho - 12, 24):
            c.create_rectangle(px, y + 42, px + 6, y + 48, fill="#D1C4E9", outline="")

        sprite = SPRITE_TORTUGA_A if (paso // 4) % 2 == 0 else SPRITE_TORTUGA_B
        tam_px = 4
        cols = len(sprite[0])

        for r_idx, fila in enumerate(sprite):
            for c_idx, ch in enumerate(fila):
                if ch == ".":
                    continue
                color = COLORES_PIXEL.get(ch)
                if not color:
                    continue
                col_dibujo = (cols - 1 - c_idx) if dir_x < 0 else c_idx
                x1 = x + col_dibujo * tam_px
                y1 = y + r_idx * tam_px
                c.create_rectangle(
                    x1, y1, x1 + tam_px, y1 + tam_px,
                    fill=color, outline=color
                )

    def _animar_burbujas(self):
        for ov, fase in self.burbujas:
            dy = 1 if ((self.paso_anim // 3) + fase) % 6 < 3 else -1
            self.canvas_fondo.move(ov, 0, dy)

    def _bucle_constante(self):
        ancho = max(self.canvas_tortuga.winfo_width(), 340)
        ancho_sprite = 14 * 4
        margen_izq = 10
        margen_der = max(ancho - ancho_sprite - 10, margen_izq + 40)

        self.paso_anim += 1
        velocidad = 2.4
        self.tortuga_x += self.direccion * velocidad

        if self.tortuga_x >= margen_der:
            self.tortuga_x = margen_der
            self.direccion = -1
        elif self.tortuga_x <= margen_izq:
            self.tortuga_x = margen_izq
            self.direccion = 1

        self._dibujar_tortuga_pixel(self.tortuga_x, 10, self.paso_anim, self.direccion)
        self._animar_burbujas()
        self.root.after(40, self._bucle_constante)

    def _cargar_registros(self) -> list[str]:
        if not os.path.exists(ARCHIVO):
            with open(ARCHIVO, "w", encoding="utf-8") as f:
                for reg in DATOS_INICIALES:
                    f.write(reg + "\n")

        registros = []
        with open(ARCHIVO, "r", encoding="utf-8") as f:
            for linea in f:
                limpia = linea.strip()
                if limpia:
                    registros.append(limpia)
        return registros

    def _guardar_registros(self, registros: list[str]):
        with open(ARCHIVO, "w", encoding="utf-8") as f:
            for reg in registros:
                f.write(reg + "\n")

    def _obtener_filas_formateadas(self) -> list[tuple[int, str, str]]:
        registros = self._cargar_registros()
        filas = []
        for idx, reg in enumerate(registros, start=1):
            if " " in reg:
                nombre, edad = reg.rsplit(" ", 1)
            else:
                nombre, edad = reg, "-"
            filas.append((idx, nombre, edad))
        return filas

    def _cargar_en_tabla(self):
        for item in self.tabla.get_children():
            self.tabla.delete(item)

        filas = self._obtener_filas_formateadas()
        for idx, nombre, edad in filas:
            tag = "par" if idx % 2 == 0 else "impar"
            self.tabla.insert("", "end", values=(idx, nombre, edad), tags=(tag,))

        self.lbl_estado.config(
            text=f"Listo! {len(filas)} registro(s) en '{ARCHIVO}'."
        )

    def escribir_iniciales(self):
        self._guardar_registros(DATOS_INICIALES)
        self._cargar_en_tabla()
        self.lbl_estado.config(text="Registros iniciales guardados en 'notas.txt'.")

    def leer_tabla(self):
        self._cargar_en_tabla()
        self.lbl_estado.config(text="Tabla actualizada desde 'notas.txt'.")

    def agregar_registro(self):
        agregar_pedro = messagebox.askyesno(
            "Agregar registro",
            "¿Deseas agregar directamente 'Pedro 18'?\n\nElige 'No' para escribir un nombre y edad nuevos.",
        )

        if agregar_pedro:
            nuevo = "Pedro 18"
        else:
            nombre = simpledialog.askstring("Nuevo registro", "Ingresa el nombre:", parent=self.root)
            if not nombre or not nombre.strip():
                return
            edad = simpledialog.askinteger("Nueva edad", "Ingresa la edad:", minvalue=1, maxvalue=120, parent=self.root)
            if edad is None:
                return
            nuevo = f"{nombre.strip()} {edad}"

        registros = self._cargar_registros()
        registros.append(nuevo)
        self._guardar_registros(registros)
        self._cargar_en_tabla()
        self.lbl_estado.config(text=f"Agregado '{nuevo}' al final.")

    def _obtener_indice_seleccionado(self, registros: list[str], accion: str) -> int | None:
        seleccion = self.tabla.selection()
        if seleccion:
            valores = self.tabla.item(seleccion[0], "values")
            if valores:
                idx = int(valores[0]) - 1
                if 0 <= idx < len(registros):
                    return idx

        num = simpledialog.askinteger(
            accion.capitalize(),
            f"Ingresa el numero de LINEA a {accion} (1 - {len(registros)}):",
            minvalue=1,
            maxvalue=len(registros),
            parent=self.root,
        )
        if num is None:
            return None
        return num - 1

    def modificar_registro(self):
        registros = self._cargar_registros()
        if not registros:
            messagebox.showinfo("Sin registros", "No hay registros para modificar.")
            return

        idx = self._obtener_indice_seleccionado(registros, "modificar")
        if idx is None:
            return

        actual = registros[idx]
        nombre_actual, edad_actual = actual.rsplit(" ", 1) if " " in actual else (actual, "")

        nuevo_nombre = simpledialog.askstring(
            "Modificar nombre",
            "Nuevo nombre:",
            initialvalue=nombre_actual,
            parent=self.root,
        )
        if not nuevo_nombre or not nuevo_nombre.strip():
            return

        edad_inicial = int(edad_actual) if edad_actual.isdigit() else 18
        nueva_edad = simpledialog.askinteger(
            "Modificar edad",
            "Nueva edad:",
            initialvalue=edad_inicial,
            minvalue=1,
            maxvalue=120,
            parent=self.root,
        )
        if nueva_edad is None:
            return

        registros[idx] = f"{nuevo_nombre.strip()} {nueva_edad}"
        self._guardar_registros(registros)
        self._cargar_en_tabla()
        self.lbl_estado.config(text=f"Linea {idx + 1} modificada.")

    def borrar_registro(self):
        registros = self._cargar_registros()
        if not registros:
            messagebox.showinfo("Sin registros", "No hay registros para borrar.")
            return

        idx = self._obtener_indice_seleccionado(registros, "borrar")
        if idx is None:
            return

        eliminado = registros.pop(idx)
        self._guardar_registros(registros)
        self._cargar_en_tabla()
        self.lbl_estado.config(text=f"Borrado '{eliminado}'.")

    def exportar_pdf(self):
        filas = self._obtener_filas_formateadas()
        ruta = filedialog.asksaveasfilename(
            title="Guardar reporte en PDF",
            defaultextension=".pdf",
            initialfile="notas.pdf",
            filetypes=[("Archivo PDF", "*.pdf")],
            parent=self.root,
        )
        if not ruta:
            return

        try:
            generar_pdf_tabla(ruta, filas)
            self.lbl_estado.config(text=f"PDF exportado en '{os.path.basename(ruta)}'.")
            messagebox.showinfo("PDF listo", f"Tu archivo PDF se guardo correctamente en:\n{ruta}")
        except OSError as exc:
            messagebox.showerror("Error al exportar", f"No se pudo guardar el PDF:\n{exc}")


def main():
    root = tk.Tk()
    GestorNotasTortugaApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()
