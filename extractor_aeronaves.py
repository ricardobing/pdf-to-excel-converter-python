"""
Extractor de Datos de Aeronaves desde PDF a Excel
Extrae información de matrículas de aeronaves del ANAC y genera un archivo Excel
"""

import re
import fitz  # PyMuPDF
from openpyxl import Workbook
from openpyxl.styles import Font, Alignment, PatternFill, Border, Side
from datetime import datetime
from pathlib import Path
import logging

# Configurar logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)


class ExtractorAeronaves:
    """Clase para extraer datos de aeronaves desde PDF de ANAC"""
    
    def __init__(self):
        self.datos_extraidos = []
        
    def extraer_fecha(self, texto: str) -> str:
        """
        Extrae fecha en formato DD-MMM-YY o DD/MM/YYYY del texto proporcionado.
        
        Args:
            texto (str): Texto del cual extraer la fecha
            
        Returns:
            str: Fecha formateada encontrada o cadena vacía si no se encuentra
            
        Examples:
            >>> extractor.extraer_fecha("Fecha: 17-DEC-03")
            '17-DEC-03'
            >>> extractor.extraer_fecha("Fecha: 05/01/2004")
            '05/01/2004'
        """
        # Buscar patrones como 17-DEC-03, 25-JAN-04, etc.
        patron_fecha1 = r'\b(\d{1,2})-([A-Z]{3})-(\d{2,4})\b'
        # Buscar patrones como 05/01/2004, 06/05/1987
        patron_fecha2 = r'\b(\d{1,2})/(\d{1,2})/(\d{4})\b'
        
        match = re.search(patron_fecha1, texto)
        if match:
            return f"{match.group(1)}-{match.group(2)}-{match.group(3)}"
        
        match = re.search(patron_fecha2, texto)
        if match:
            # Convertir a formato DD/MM/YYYY
            dia, mes, anio = match.groups()
            return f"{dia.zfill(2)}/{mes.zfill(2)}/{anio}"
        
        return ""
    
    def extraer_numero_serie(self, texto: str) -> str:
        """
        Extrae el número de serie de la aeronave del texto.
        
        Busca patrones como "N° Serie: 21005" o "N° Serie. 25-7956030".
        
        Args:
            texto (str): Texto del cual extraer el número de serie
            
        Returns:
            str: Número de serie encontrado o cadena vacía si no se encuentra
        """
        # Buscar patrones como "N° Serie: 21005" o "N° Serie. 25-7956030"
        patron = r'N[°º]?\s*Serie[:\.]?\s*([A-Z0-9\-]+)'
        match = re.search(patron, texto, re.IGNORECASE)
        if match:
            return match.group(1).strip()
        
        # Buscar números que parecen series
        patron2 = r'\b(\d{3,7}|\d{2,3}-\d{6,8})\b'
        matches = re.findall(patron2, texto)
        if matches:
            # Retornar el primero que no sea un CUIT o teléfono
            for m in matches:
                if len(m) <= 8 or '-' in m:
                    return m
        
        return ""
    
    def extraer_cuit(self, texto: str) -> str:
        """
        Extrae el CUIT (Código Único de Identificación Tributaria) del texto.
        
        Valida que el número de 11 dígitos comience con prefijos válidos
        (20, 23, 27, 30, 33, 34).
        
        Args:
            texto (str): Texto del cual extraer el CUIT
            
        Returns:
            str: CUIT de 11 dígitos o cadena vacía si no se encuentra válido
        """
        # Buscar patrón CUIT: 30688937384, 20325286238, etc.
        patron = r'\b(\d{11})\b'
        matches = re.findall(patron, texto)
        
        for match in matches:
            # Validar que sea un CUIT (comienza con 20, 23, 27, 30, 33, 34)
            if match[:2] in ['20', '23', '27', '30', '33', '34']:
                return match
        
        return ""
    
    def extraer_email(self, texto: str) -> str:
        """
        Extrae dirección de correo electrónico del texto.
        
        Args:
            texto (str): Texto del cual extraer el email
            
        Returns:
            str: Dirección de email encontrada o cadena vacía si no se encuentra
        """
        patron = r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b'
        match = re.search(patron, texto)
        return match.group(0) if match else ""
    
    def extraer_telefono(self, texto: str) -> str:
        """
        Extrae número de teléfono del texto (8-10 dígitos).
        
        Filtra números que no sean CUIT ni códigos postales.
        
        Args:
            texto (str): Texto del cual extraer el teléfono
            
        Returns:
            str: Número de teléfono encontrado o cadena vacía si no se encuentra
        """
        # Buscar números de 8-10 dígitos que no sean CUIT
        patron = r'\b(\d{8,10})\b'
        matches = re.findall(patron, texto)
        
        cuit = self.extraer_cuit(texto)
        
        for match in matches:
            # Excluir si es el CUIT o parte de él
            if match != cuit and match not in cuit:
                # Excluir números que parecen códigos postales (4 dígitos)
                if len(match) >= 8:
                    return match
        
        return ""
    
    def limpiar_texto(self, texto: str) -> str:
        """
        Limpia y normaliza el texto eliminando espacios múltiples.
        
        Args:
            texto (str): Texto a limpiar
            
        Returns:
            str: Texto normalizado sin espacios múltiples
        """
        # Reemplazar múltiples espacios por uno solo
        texto = re.sub(r'\s+', ' ', texto)
        return texto.strip()
    
    def extraer_seccion(self, texto_seccion: str) -> dict:
        """
        Extrae datos estructurados de una sección individual del PDF.
        
        Procesa el texto de una sección de aeronave y extrae todos los campos
        relevantes usando expresiones regulares y lógica de parsing.
        
        Args:
            texto_seccion (str): Texto de la sección a procesar
            
        Returns:
            dict: Diccionario con los campos extraídos:
                - MATRICULA: Matrícula de la aeronave (ej: LV-AGC)
                - MARCA: Fabricante
                - MODELO: Modelo de aeronave
                - FECHA DE MATRICULACION: Fecha de registro
                - NRO DE SERIE: Número de serie
                - TITULAR REGISTRAL: Propietario registrado
                - DOMICILIO: Dirección del propietario
                - CUIT: CUIT del propietario
                - EMAIL: Correo electrónico de contacto
                - TELEFONO: Número de teléfono
        """
        lineas = texto_seccion.split('\n')
        
        datos = {
            'MATRICULA': '',
            'MARCA': '',
            'MODELO': '',
            'FECHA DE MATRICULACION': '',
            'NRO DE SERIE': '',
            'TITULAR REGISTRAL': '',
            'DOMICILIO': '',
            'CUIT': '',
            'EMAIL': '',
            'TELEFONO': ''
        }
        
        texto_completo = ' '.join(lineas)
        
        # Extraer Matrícula (primera línea, formato: "Matricula: LV-XXX")
        for linea in lineas[:3]:
            if 'Matricula' in linea or 'Matrícula' in linea:
                match = re.search(r'(LV-[A-Z]{3})', linea, re.IGNORECASE)
                if match:
                    datos['MATRICULA'] = match.group(1).upper()
                    break
        
        # Extraer Marca/Modelo (línea con "Marca / Modelo:")
        for i, linea in enumerate(lineas):
            if 'Marca' in linea and 'Modelo' in linea:
                # La marca y modelo suelen estar en la misma línea o siguiente
                match = re.search(r'Marca\s*[/:]?\s*Modelo[:\.]?\s*(.+?)(?=\s+N[°º]?\s*Serie|$)', linea, re.IGNORECASE)
                if match:
                    marca_modelo = match.group(1).strip()
                    # Separar marca y modelo (puede estar separado por / o por espacios)
                    partes = re.split(r'\s*/\s*', marca_modelo, 1)
                    if len(partes) >= 1:
                        datos['MARCA'] = partes[0].strip()
                        if len(partes) >= 2:
                            # Limpiar el modelo de cualquier dato extra
                            modelo = partes[1].strip()
                            # Remover N° Serie si se coló
                            modelo = re.sub(r'\s+N[°º]?\s*Serie.*', '', modelo, flags=re.IGNORECASE)
                            datos['MODELO'] = modelo
                break
        
        # Extraer Fecha de Matriculación
        for linea in lineas:
            if 'Fecha Matriculacion' in linea or 'Fecha Matriculación' in linea:
                fecha = self.extraer_fecha(linea)
                if fecha:
                    datos['FECHA DE MATRICULACION'] = fecha
                break
        
        # Extraer Número de Serie
        datos['NRO DE SERIE'] = self.extraer_numero_serie(texto_completo)
        
        # Extraer Titular Registral (después de "Titular Registral" o nombre en mayúsculas)
        titular_encontrado = False
        titular_lineas = []
        lineas_despues_titular = 0
        
        for i, linea in enumerate(lineas):
            # Buscar la línea que contiene "Titular Registral" (ignorar si también tiene CUIT/Domicilio que son headers)
            if ('Titular Registral' in linea or 'Titularidad' in linea) and not titular_encontrado:
                titular_encontrado = True
                continue
            
            if titular_encontrado:
                lineas_despues_titular += 1
                # Recoger líneas que parecen ser el titular (mayúsculas, nombres propios)
                linea_limpia = linea.strip()
                
                # Saltar líneas vacías
                if not linea_limpia:
                    continue
                
                # Saltar líneas de encabezado (que solo contienen labels como "Domicilio", "Teléfonos", etc.)
                if re.match(r'^\s*(Domicilio|Teléfonos|Mail|Tipo y N)\s*$', linea_limpia, re.IGNORECASE):
                    continue
                
                # Detener si encontramos estas palabras clave en una línea con datos reales
                if lineas_despues_titular > 3 and len(titular_lineas) > 0:
                    # Ya tenemos al menos un titular y han pasado varias líneas
                    if not (linea_limpia[0].isupper() if linea_limpia else False):
                        break
                
                # Si es solo un número (CUIT, teléfono), no es el titular, pero seguir buscando
                if linea_limpia.isdigit():
                    if len(titular_lineas) > 0:  # Ya tenemos titular, detener
                        break
                    continue
                
                # Verificar si es porcentaje
                if '100%' in linea or re.match(r'^\d+%$', linea_limpia):
                    break
                
                # Si es una línea con nombre (mayúsculas principalmente)
                # Contar cuántas letras son mayúsculas
                letras = [c for c in linea_limpia if c.isalpha()]
                if letras:
                    mayusculas = sum(1 for c in letras if c.isupper())
                    proporcion_mayusculas = mayusculas / len(letras)
                    
                    # Si al menos 60% son mayúsculas y no tiene muchos números
                    digitos = sum(1 for c in linea_limpia if c.isdigit())
                    if proporcion_mayusculas >= 0.6 and digitos < len(linea_limpia) * 0.3:
                        titular_lineas.append(linea_limpia)
                    elif len(titular_lineas) > 0:
                        # Ya teníamos titular, detener
                        break
        
        if titular_lineas:
            datos['TITULAR REGISTRAL'] = ' '.join(titular_lineas)
        
        # Extraer Domicilio (buscar direcciones con N°, calle, localidad)
        domicilio_encontrado = False
        domicilio_lineas = []
        
        for i, linea in enumerate(lineas):
            if 'Domicilio' in linea and not 'Tipo' in linea:
                domicilio_encontrado = True
                # Puede estar en la misma línea (después de "Domicilio" pero antes de "Mail")
                partes = re.split(r'Domicilio', linea, maxsplit=1)
                if len(partes) > 1:
                    resto = partes[1].strip()
                    # Remover "Mail" si aparece
                    resto = re.sub(r'\s*Mail.*$', '', resto)
                    if resto and len(resto) > 3:
                        domicilio_lineas.append(resto)
                continue
            
            if domicilio_encontrado:
                # Recoger líneas de dirección
                linea_limpia = linea.strip()
                if linea_limpia and not any(x in linea for x in ['CUIT', 'Mail', 'Tipo', 'Teléfono', '100%', 'Titular']):
                    # Verificar si parece una dirección
                    if re.search(r'(N°|Nº|N\s*°|[Aa]v\.|[Cc]alle|[Ss]an|[Vv]alle|[Pp]asaje|[Bb]arrio)', linea) or \
                       re.search(r'\d{4}\s*\([A-Z]{2,}\)', linea):  # Código postal
                        domicilio_lineas.append(linea_limpia)
                    elif len(domicilio_lineas) > 0:
                        break
        
        if domicilio_lineas:
            datos['DOMICILIO'] = ' '.join(domicilio_lineas)
        
        # Extraer CUIT, Email, Teléfono
        datos['CUIT'] = self.extraer_cuit(texto_completo)
        datos['EMAIL'] = self.extraer_email(texto_completo)
        datos['TELEFONO'] = self.extraer_telefono(texto_completo)
        
        return datos
    
    def procesar_pdf(self, ruta_pdf: str, callback_progreso=None) -> bool:
        """
        Procesa el PDF completo y extrae todos los registros de aeronaves.
        
        Lee el archivo PDF página por página, identifica secciones de aeronaves
        y extrae datos estructurados de cada una.
        
        Args:
            ruta_pdf (str): Ruta completa al archivo PDF a procesar
            callback_progreso (callable, optional): Función callback para reportar
                progreso. Recibe (pagina_actual, total_paginas)
                
        Returns:
            bool: True si el procesamiento fue exitoso, False en caso de error
            
        Examples:
            >>> extractor = ExtractorAeronaves()
            >>> def mi_callback(actual, total):
            ...     print(f"Procesando {actual}/{total}")
            >>> extractor.procesar_pdf("aeronaves.pdf", callback_progreso=mi_callback)
            True
        """
        logger.info(f"Iniciando procesamiento de {ruta_pdf}")
        
        try:
            doc = fitz.open(ruta_pdf)
            total_paginas = len(doc)
            logger.info(f"Total de páginas: {total_paginas}")
            
            for num_pagina in range(total_paginas):
                if callback_progreso:
                    callback_progreso(num_pagina + 1, total_paginas)
                
                pagina = doc[num_pagina]
                texto = pagina.get_text()
                
                # Dividir página en secciones (cada sección comienza con "Matricula:")
                secciones = re.split(r'(?=Matr[ií]cula[:\.]?\s+LV-)', texto, flags=re.IGNORECASE)
                
                for seccion in secciones:
                    if 'LV-' in seccion and len(seccion) > 50:  # Filtrar secciones válidas
                        datos = self.extraer_seccion(seccion)
                        if datos['MATRICULA']:  # Solo agregar si tiene matrícula
                            self.datos_extraidos.append(datos)
                            logger.debug(f"Extraído: {datos['MATRICULA']}")
            
            doc.close()
            logger.info(f"Extracción completada: {len(self.datos_extraidos)} registros")
            return True
            
        except Exception as e:
            logger.error(f"Error procesando PDF: {str(e)}")
            return False
    
    def generar_excel(self, ruta_salida: str) -> bool:
        """
        Genera archivo Excel con los datos extraídos y formato profesional.
        
        Crea un archivo Excel con encabezados estilizados, bordes, y anchos
        de columna optimizados. Los datos se organizan en columnas con los
        campos extraídos.
        
        Args:
            ruta_salida (str): Ruta completa donde guardar el archivo Excel
            
        Returns:
            bool: True si la generación fue exitosa, False en caso de error
            
        Note:
            El archivo Excel incluye:
            - Encabezados con formato (fondo azul, texto blanco)
            - Bordes en todas las celdas
            - Anchos de columna optimizados
            - Ajuste automático de texto
        """
        logger.info(f"Generando Excel en {ruta_salida}")
        
        try:
            wb = Workbook()
            ws = wb.active
            ws.title = "Listado de aeronaves RNA"
            
            # Definir encabezados
            encabezados = [
                'MATRICULA', 'MARCA', 'MODELO', 'FECHA DE MATRICULACION',
                'NRO DE SERIE', 'TITULAR REGISTRAL', 'DOMICILIO',
                'CUIT', 'EMAIL', 'TELEFONO'
            ]
            
            # Estilo para encabezados
            header_font = Font(bold=True, color="FFFFFF", size=11)
            header_fill = PatternFill(start_color="4472C4", end_color="4472C4", fill_type="solid")
            header_alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)
            border = Border(
                left=Side(style='thin'),
                right=Side(style='thin'),
                top=Side(style='thin'),
                bottom=Side(style='thin')
            )
            
            # Escribir encabezados
            for col_num, encabezado in enumerate(encabezados, 1):
                celda = ws.cell(row=1, column=col_num)
                celda.value = encabezado
                celda.font = header_font
                celda.fill = header_fill
                celda.alignment = header_alignment
                celda.border = border
            
            # Escribir datos
            for row_num, datos in enumerate(self.datos_extraidos, 2):
                for col_num, encabezado in enumerate(encabezados, 1):
                    celda = ws.cell(row=row_num, column=col_num)
                    celda.value = datos.get(encabezado, '')
                    celda.border = border
                    celda.alignment = Alignment(vertical="top", wrap_text=True)
            
            # Ajustar anchos de columna
            anchos = {
                'A': 12,  # MATRICULA
                'B': 15,  # MARCA
                'C': 20,  # MODELO
                'D': 20,  # FECHA
                'E': 15,  # NRO SERIE
                'F': 30,  # TITULAR
                'G': 40,  # DOMICILIO
                'H': 15,  # CUIT
                'I': 25,  # EMAIL
                'J': 15   # TELEFONO
            }
            
            for col, ancho in anchos.items():
                ws.column_dimensions[col].width = ancho
            
            # Configurar altura de fila de encabezado
            ws.row_dimensions[1].height = 30
            
            # Guardar archivo
            wb.save(ruta_salida)
            logger.info(f"Excel generado exitosamente con {len(self.datos_extraidos)} registros")
            return True
            
        except Exception as e:
            logger.error(f"Error generando Excel: {str(e)}")
            return False


def main():
    """Función principal para pruebas"""
    extractor = ExtractorAeronaves()
    
    # Ejemplo de uso
    pdf_path = "entrada.pdf"
    excel_path = "salida.xlsx"
    
    if extractor.procesar_pdf(pdf_path):
        extractor.generar_excel(excel_path)
        print(f"Proceso completado. {len(extractor.datos_extraidos)} registros extraídos.")
    else:
        print("Error en el procesamiento.")


if __name__ == "__main__":
    main()
