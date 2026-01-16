"""
Advanced Usage Example - PDF to Excel Converter
================================================

This example demonstrates advanced features:
- Custom progress callbacks
- Error handling
- Logging configuration
- Data validation
- Custom filtering
"""

from extractor_aeronaves import ExtractorAeronaves
from pathlib import Path
import logging
import sys
from datetime import datetime


def configurar_logging():
    """Configure detailed logging"""
    log_filename = f"extraction_{datetime.now().strftime('%Y%m%d_%H%M%S')}.log"
    
    logging.basicConfig(
        level=logging.DEBUG,
        format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
        handlers=[
            logging.FileHandler(log_filename, encoding='utf-8'),
            logging.StreamHandler(sys.stdout)
        ]
    )
    
    return log_filename


def callback_progreso(pagina_actual, total_paginas):
    """Custom progress callback with percentage and ETA"""
    porcentaje = (pagina_actual / total_paginas) * 100
    
    # Progress bar
    barra_longitud = 40
    bloques_llenos = int(barra_longitud * pagina_actual / total_paginas)
    barra = "█" * bloques_llenos + "░" * (barra_longitud - bloques_llenos)
    
    print(f"\r[{barra}] {porcentaje:5.1f}% | Page {pagina_actual}/{total_paginas}", end='')
    
    if pagina_actual == total_paginas:
        print()  # New line when complete


def validar_registro(datos):
    """Validate extracted data"""
    errores = []
    
    # Check required fields
    if not datos.get('MATRICULA'):
        errores.append("Missing aircraft registration")
    
    if not datos.get('MARCA'):
        errores.append("Missing manufacturer")
    
    # Validate CUIT format (11 digits)
    cuit = datos.get('CUIT', '')
    if cuit and (not cuit.isdigit() or len(cuit) != 11):
        errores.append(f"Invalid CUIT format: {cuit}")
    
    # Validate email
    email = datos.get('EMAIL', '')
    if email and '@' not in email:
        errores.append(f"Invalid email: {email}")
    
    return errores


def filtrar_por_fabricante(datos_extraidos, fabricante):
    """Filter records by manufacturer"""
    return [
        datos for datos in datos_extraidos 
        if fabricante.upper() in datos.get('MARCA', '').upper()
    ]


def main():
    """Advanced extraction workflow with full error handling"""
    
    print("=" * 70)
    print("PDF to Excel Converter - Advanced Example")
    print("=" * 70)
    print()
    
    # Configure logging
    log_file = configurar_logging()
    logger = logging.getLogger(__name__)
    logger.info("Starting advanced extraction process")
    
    # Configuration
    pdf_input = "sample_aircraft_data.pdf"
    excel_output = "extracted_data_advanced.xlsx"
    
    try:
        # Validate input file
        if not Path(pdf_input).exists():
            logger.error(f"Input file not found: {pdf_input}")
            print(f"❌ Error: File '{pdf_input}' not found")
            return 1
        
        # Get file size
        file_size = Path(pdf_input).stat().st_size / (1024 * 1024)  # MB
        logger.info(f"Input file size: {file_size:.2f} MB")
        print(f"📄 Processing: {pdf_input} ({file_size:.2f} MB)")
        
        # Initialize extractor
        extractor = ExtractorAeronaves()
        logger.info("ExtractorAeronaves initialized")
        
        # Process PDF with custom callback
        print("🔄 Extracting data from PDF...")
        print()
        
        success = extractor.procesar_pdf(pdf_input, callback_progreso=callback_progreso)
        
        if not success:
            logger.error("PDF processing failed")
            print("❌ Error processing PDF file")
            return 1
        
        # Analyze results
        num_records = len(extractor.datos_extraidos)
        logger.info(f"Extracted {num_records} records")
        print()
        print(f"✅ Extracted {num_records} aircraft records")
        
        # Validate data
        print("🔍 Validating extracted data...")
        registros_con_errores = 0
        
        for i, datos in enumerate(extractor.datos_extraidos):
            errores = validar_registro(datos)
            if errores:
                registros_con_errores += 1
                logger.warning(f"Record {i+1} validation errors: {', '.join(errores)}")
        
        if registros_con_errores > 0:
            print(f"⚠️  {registros_con_errores} records with validation warnings")
            logger.warning(f"{registros_con_errores} records have validation issues")
        else:
            print("✅ All records validated successfully")
        
        # Display statistics
        print()
        print("-" * 70)
        print("📊 Statistics:")
        print("-" * 70)
        
        # Count by manufacturer
        fabricantes = {}
        for datos in extractor.datos_extraidos:
            marca = datos.get('MARCA', 'Unknown')
            fabricantes[marca] = fabricantes.get(marca, 0) + 1
        
        print(f"Total records: {num_records}")
        print(f"Unique manufacturers: {len(fabricantes)}")
        print()
        print("Top 5 manufacturers:")
        for marca, count in sorted(fabricantes.items(), key=lambda x: x[1], reverse=True)[:5]:
            print(f"  {marca:20s}: {count:3d} aircraft")
        
        # Example: Filter Boeing aircraft
        boeing_aircraft = filtrar_por_fabricante(extractor.datos_extraidos, "BOEING")
        if boeing_aircraft:
            print()
            print(f"Found {len(boeing_aircraft)} Boeing aircraft")
            logger.info(f"Boeing aircraft count: {len(boeing_aircraft)}")
        
        # Generate Excel
        print()
        print(f"📊 Generating Excel file: {excel_output}")
        
        if extractor.generar_excel(excel_output):
            output_path = Path(excel_output).absolute()
            output_size = output_path.stat().st_size / 1024  # KB
            
            print(f"✅ Excel file created successfully!")
            print(f"   Location: {output_path}")
            print(f"   Size: {output_size:.1f} KB")
            
            logger.info(f"Excel file generated: {output_path} ({output_size:.1f} KB)")
        else:
            logger.error("Excel generation failed")
            print("❌ Error generating Excel file")
            return 1
        
        # Display sample record
        if num_records > 0:
            print()
            print("-" * 70)
            print("Sample record (first entry):")
            print("-" * 70)
            
            primer_registro = extractor.datos_extraidos[0]
            for campo, valor in primer_registro.items():
                print(f"{campo:25s}: {valor}")
        
        print()
        print("=" * 70)
        print("✅ Process completed successfully!")
        print(f"📝 Log file: {log_file}")
        print("=" * 70)
        
        return 0
        
    except KeyboardInterrupt:
        logger.warning("Process interrupted by user")
        print("\n⚠️  Process interrupted by user")
        return 130
        
    except Exception as e:
        logger.exception("Unexpected error occurred")
        print(f"\n❌ Unexpected error: {e}")
        return 1


if __name__ == "__main__":
    sys.exit(main())
