"""
Script de prueba para verificar la extracción de datos
Ejecutar este archivo para probar sin necesidad de GUI
"""

from extractor_aeronaves import ExtractorAeronaves
import sys
from pathlib import Path


def prueba_basica():
    """Prueba básica de extracción"""
    print("="*60)
    print("PRUEBA DEL EXTRACTOR DE AERONAVES")
    print("="*60)
    print()
    
    # Texto de ejemplo de una sección del PDF
    texto_ejemplo = """
    Matricula: LV-AGC  Marca / Modelo: BOEING / 737-241  N° Serie: 21005
    Fecha Matriculacion: 17-DEC-03
    
    Datos Legales
    Titularidad
    Titular Registral                                CUIT           Tipo y N° Documento
    Domicilio                                        Mail           
    Teléfonos
    
    SOUTHERN WINDS SA
    30688937384
    SUIPACHA N°1111 P$26 (CABA-CF)
    info@southernwinds.com
    1145678900
    100%
    """
    
    extractor = ExtractorAeronaves()
    datos = extractor.extraer_seccion(texto_ejemplo)
    
    print("Datos extraídos de la sección de ejemplo:")
    print("-" * 60)
    for campo, valor in datos.items():
        print(f"{campo:25s}: {valor}")
    print()
    
    # Verificar que se extrajeron los datos principales
    if datos['MATRICULA'] == 'LV-AGC':
        print("✓ Matrícula extraída correctamente")
    else:
        print("✗ Error en extracción de matrícula")
    
    if 'BOEING' in datos['MARCA']:
        print("✓ Marca extraída correctamente")
    else:
        print("✗ Error en extracción de marca")
    
    if datos['NRO DE SERIE']:
        print("✓ Número de serie extraído")
    else:
        print("✗ Error en extracción de número de serie")
    
    if datos['CUIT']:
        print("✓ CUIT extraído correctamente")
    else:
        print("✗ Error en extracción de CUIT")
    
    print()
    print("="*60)
    print("Prueba completada")
    print("="*60)


def prueba_con_archivo(ruta_pdf):
    """Prueba con un archivo PDF real"""
    print("="*60)
    print("PRUEBA CON ARCHIVO PDF")
    print("="*60)
    print()
    
    if not Path(ruta_pdf).exists():
        print(f"ERROR: El archivo {ruta_pdf} no existe")
        return
    
    print(f"Procesando: {ruta_pdf}")
    print()
    
    extractor = ExtractorAeronaves()
    
    def mostrar_progreso(pagina, total):
        porcentaje = (pagina / total) * 100
        print(f"\rProcesando: {pagina}/{total} páginas ({porcentaje:.1f}%)", end="")
    
    if extractor.procesar_pdf(ruta_pdf, callback_progreso=mostrar_progreso):
        print()
        print(f"\n✓ Extracción completada: {len(extractor.datos_extraidos)} registros")
        
        # Guardar Excel
        ruta_excel = Path(ruta_pdf).stem + "_extraido.xlsx"
        if extractor.generar_excel(ruta_excel):
            print(f"✓ Excel generado: {ruta_excel}")
        else:
            print("✗ Error al generar Excel")
    else:
        print("\n✗ Error al procesar PDF")
    
    print()
    print("="*60)


def main():
    """Función principal"""
    print("\n" + "="*60)
    print(" EXTRACTOR DE AERONAVES ANAC - MODO PRUEBA")
    print("="*60 + "\n")
    
    if len(sys.argv) > 1:
        # Si se proporciona un archivo como argumento
        ruta_pdf = sys.argv[1]
        prueba_con_archivo(ruta_pdf)
    else:
        # Prueba básica sin archivo
        print("Ejecutando prueba básica con datos de ejemplo...")
        print("(Para probar con un archivo PDF, ejecute: python test_extractor.py ruta/al/archivo.pdf)")
        print()
        prueba_basica()
    
    input("\nPresione ENTER para salir...")


if __name__ == "__main__":
    main()
