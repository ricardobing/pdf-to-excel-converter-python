"""
Interfaz Gráfica para el Extractor de Aeronaves
"""

import tkinter as tk
from tkinter import ttk, filedialog, messagebox
from pathlib import Path
import threading
from extractor_aeronaves import ExtractorAeronaves


class AplicacionExtractor:
    """Aplicación con interfaz gráfica para extraer datos de PDF"""
    
    def __init__(self, root):
        self.root = root
        self.root.title("Extractor de Aeronaves ANAC - PDF a Excel")
        self.root.geometry("700x500")
        self.root.resizable(False, False)
        
        # Variables
        self.archivo_pdf = tk.StringVar()
        self.archivo_excel = tk.StringVar()
        self.procesando = False
        
        self.crear_interfaz()
        
    def crear_interfaz(self):
        """Crea la interfaz gráfica"""
        
        # Frame principal
        main_frame = ttk.Frame(self.root, padding="20")
        main_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        # Título
        titulo = ttk.Label(
            main_frame,
            text="Extractor de Aeronaves ANAC",
            font=("Arial", 16, "bold")
        )
        titulo.grid(row=0, column=0, columnspan=3, pady=(0, 10))
        
        subtitulo = ttk.Label(
            main_frame,
            text="Convierte listados de aeronaves en PDF a formato Excel",
            font=("Arial", 10)
        )
        subtitulo.grid(row=1, column=0, columnspan=3, pady=(0, 20))
        
        # Sección: Archivo PDF de entrada
        ttk.Label(
            main_frame,
            text="1. Archivo PDF de entrada:",
            font=("Arial", 10, "bold")
        ).grid(row=2, column=0, sticky=tk.W, pady=(10, 5))
        
        ttk.Entry(
            main_frame,
            textvariable=self.archivo_pdf,
            width=50,
            state="readonly"
        ).grid(row=3, column=0, columnspan=2, sticky=(tk.W, tk.E), padx=(0, 10))
        
        ttk.Button(
            main_frame,
            text="Seleccionar PDF",
            command=self.seleccionar_pdf
        ).grid(row=3, column=2, sticky=tk.E)
        
        # Sección: Archivo Excel de salida
        ttk.Label(
            main_frame,
            text="2. Archivo Excel de salida:",
            font=("Arial", 10, "bold")
        ).grid(row=4, column=0, sticky=tk.W, pady=(20, 5))
        
        ttk.Entry(
            main_frame,
            textvariable=self.archivo_excel,
            width=50,
            state="readonly"
        ).grid(row=5, column=0, columnspan=2, sticky=(tk.W, tk.E), padx=(0, 10))
        
        ttk.Button(
            main_frame,
            text="Guardar como",
            command=self.seleccionar_excel
        ).grid(row=5, column=2, sticky=tk.E)
        
        # Botón de procesar
        self.btn_procesar = ttk.Button(
            main_frame,
            text="PROCESAR ARCHIVO",
            command=self.iniciar_procesamiento,
            style="Accent.TButton"
        )
        self.btn_procesar.grid(row=6, column=0, columnspan=3, pady=(30, 10), ipadx=20, ipady=10)
        
        # Barra de progreso
        self.progreso = ttk.Progressbar(
            main_frame,
            mode='determinate',
            length=600
        )
        self.progreso.grid(row=7, column=0, columnspan=3, pady=(10, 5))
        
        # Etiqueta de estado
        self.lbl_estado = ttk.Label(
            main_frame,
            text="Esperando archivos...",
            font=("Arial", 9)
        )
        self.lbl_estado.grid(row=8, column=0, columnspan=3)
        
        # Área de log
        ttk.Label(
            main_frame,
            text="Registro de actividad:",
            font=("Arial", 9, "bold")
        ).grid(row=9, column=0, sticky=tk.W, pady=(20, 5))
        
        # Frame para el text widget con scrollbar
        log_frame = ttk.Frame(main_frame)
        log_frame.grid(row=10, column=0, columnspan=3, sticky=(tk.W, tk.E, tk.N, tk.S), pady=(0, 10))
        
        self.text_log = tk.Text(log_frame, height=10, width=70, state='disabled', wrap='word')
        scrollbar = ttk.Scrollbar(log_frame, command=self.text_log.yview)
        self.text_log.configure(yscrollcommand=scrollbar.set)
        
        self.text_log.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        scrollbar.grid(row=0, column=1, sticky=(tk.N, tk.S))
        
        # Información adicional
        info = ttk.Label(
            main_frame,
            text="© 2025 - Extractor de Aeronaves ANAC | Versión 1.0",
            font=("Arial", 8),
            foreground="gray"
        )
        info.grid(row=11, column=0, columnspan=3, pady=(10, 0))
        
    def agregar_log(self, mensaje):
        """Agrega un mensaje al área de log"""
        self.text_log.configure(state='normal')
        self.text_log.insert(tk.END, f"{mensaje}\n")
        self.text_log.see(tk.END)
        self.text_log.configure(state='disabled')
        
    def seleccionar_pdf(self):
        """Abre diálogo para seleccionar archivo PDF"""
        archivo = filedialog.askopenfilename(
            title="Seleccionar archivo PDF",
            filetypes=[("Archivos PDF", "*.pdf"), ("Todos los archivos", "*.*")]
        )
        
        if archivo:
            self.archivo_pdf.set(archivo)
            self.agregar_log(f"PDF seleccionado: {Path(archivo).name}")
            
            # Sugerir nombre para el Excel
            if not self.archivo_excel.get():
                ruta_pdf = Path(archivo)
                ruta_excel = ruta_pdf.parent / f"{ruta_pdf.stem}_extraido.xlsx"
                self.archivo_excel.set(str(ruta_excel))
    
    def seleccionar_excel(self):
        """Abre diálogo para seleccionar ubicación del Excel"""
        archivo = filedialog.asksaveasfilename(
            title="Guardar archivo Excel",
            defaultextension=".xlsx",
            filetypes=[("Archivos Excel", "*.xlsx"), ("Todos los archivos", "*.*")]
        )
        
        if archivo:
            self.archivo_excel.set(archivo)
            self.agregar_log(f"Excel de salida: {Path(archivo).name}")
    
    def actualizar_progreso(self, pagina_actual, total_paginas):
        """Actualiza la barra de progreso"""
        porcentaje = (pagina_actual / total_paginas) * 100
        self.progreso['value'] = porcentaje
        self.lbl_estado.config(text=f"Procesando página {pagina_actual} de {total_paginas}...")
        self.root.update_idletasks()
    
    def procesar_archivo(self):
        """Procesa el archivo PDF (se ejecuta en un hilo separado)"""
        try:
            self.agregar_log("="*60)
            self.agregar_log("Iniciando extracción de datos...")
            
            extractor = ExtractorAeronaves()
            
            # Procesar PDF
            exito = extractor.procesar_pdf(
                self.archivo_pdf.get(),
                callback_progreso=self.actualizar_progreso
            )
            
            if not exito:
                raise Exception("Error al procesar el PDF")
            
            self.agregar_log(f"Extracción completada: {len(extractor.datos_extraidos)} registros encontrados")
            
            # Generar Excel
            self.lbl_estado.config(text="Generando archivo Excel...")
            self.progreso['value'] = 100
            
            exito = extractor.generar_excel(self.archivo_excel.get())
            
            if not exito:
                raise Exception("Error al generar el Excel")
            
            self.agregar_log(f"Archivo Excel generado exitosamente")
            self.agregar_log(f"Ubicación: {self.archivo_excel.get()}")
            self.agregar_log("="*60)
            
            self.lbl_estado.config(text="¡Proceso completado exitosamente!")
            
            messagebox.showinfo(
                "Proceso Completado",
                f"Extracción completada exitosamente.\n\n"
                f"Registros procesados: {len(extractor.datos_extraidos)}\n"
                f"Archivo generado: {Path(self.archivo_excel.get()).name}"
            )
            
        except Exception as e:
            self.agregar_log(f"ERROR: {str(e)}")
            self.lbl_estado.config(text="Error en el procesamiento")
            messagebox.showerror("Error", f"Error durante el procesamiento:\n{str(e)}")
        
        finally:
            self.procesando = False
            self.btn_procesar.config(state='normal')
            self.progreso['value'] = 0
    
    def iniciar_procesamiento(self):
        """Inicia el procesamiento en un hilo separado"""
        if self.procesando:
            return
        
        if not self.archivo_pdf.get():
            messagebox.showwarning("Advertencia", "Por favor seleccione un archivo PDF")
            return
        
        if not self.archivo_excel.get():
            messagebox.showwarning("Advertencia", "Por favor especifique la ubicación del archivo Excel")
            return
        
        self.procesando = True
        self.btn_procesar.config(state='disabled')
        self.progreso['value'] = 0
        
        # Ejecutar en hilo separado para no bloquear la UI
        hilo = threading.Thread(target=self.procesar_archivo, daemon=True)
        hilo.start()


def main():
    """Función principal"""
    root = tk.Tk()
    app = AplicacionExtractor(root)
    root.mainloop()


if __name__ == "__main__":
    main()
