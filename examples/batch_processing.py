"""
Batch Processing Example - PDF to Excel Converter
==================================================

Process multiple PDF files from a directory and generate
individual Excel files for each.
"""

from extractor_aeronaves import ExtractorAeronaves
from pathlib import Path
import logging
from datetime import datetime
import sys


def procesar_archivo(pdf_path, output_dir):
    """Process a single PDF file"""
    try:
        # Generate output filename
        excel_filename = pdf_path.stem + "_extracted.xlsx"
        excel_path = output_dir / excel_filename
        
        print(f"\n📄 Processing: {pdf_path.name}")
        print(f"   Output: {excel_filename}")
        
        # Initialize extractor
        extractor = ExtractorAeronaves()
        
        # Process PDF
        if not extractor.procesar_pdf(str(pdf_path)):
            print(f"   ❌ Error processing PDF")
            return False
        
        num_records = len(extractor.datos_extraidos)
        print(f"   ✅ Extracted {num_records} records")
        
        # Generate Excel
        if not extractor.generar_excel(str(excel_path)):
            print(f"   ❌ Error generating Excel")
            return False
        
        print(f"   ✅ Excel created successfully")
        return True
        
    except Exception as e:
        print(f"   ❌ Error: {e}")
        logging.error(f"Error processing {pdf_path}: {e}")
        return False


def main():
    """Batch process all PDF files in a directory"""
    
    print("=" * 70)
    print("PDF to Excel Converter - Batch Processing")
    print("=" * 70)
    print()
    
    # Configuration
    input_dir = Path("./input_pdfs")  # Directory with PDF files
    output_dir = Path("./output_excel")  # Directory for Excel files
    
    # Setup logging
    log_filename = f"batch_processing_{datetime.now().strftime('%Y%m%d_%H%M%S')}.log"
    logging.basicConfig(
        filename=log_filename,
        level=logging.INFO,
        format='%(asctime)s - %(levelname)s - %(message)s'
    )
    
    # Validate directories
    if not input_dir.exists():
        print(f"❌ Input directory not found: {input_dir}")
        print(f"   Creating directory...")
        input_dir.mkdir(parents=True, exist_ok=True)
        print(f"   ✅ Directory created. Please add PDF files and run again.")
        return 1
    
    # Create output directory if it doesn't exist
    output_dir.mkdir(parents=True, exist_ok=True)
    print(f"📁 Input directory: {input_dir.absolute()}")
    print(f"📁 Output directory: {output_dir.absolute()}")
    print()
    
    # Find all PDF files
    pdf_files = list(input_dir.glob("*.pdf"))
    
    if not pdf_files:
        print(f"❌ No PDF files found in {input_dir}")
        print(f"   Please add PDF files to the input directory")
        return 1
    
    print(f"Found {len(pdf_files)} PDF files to process")
    print("-" * 70)
    
    # Process each file
    resultados = {
        'exitosos': 0,
        'fallidos': 0,
        'total_registros': 0
    }
    
    start_time = datetime.now()
    
    for i, pdf_path in enumerate(pdf_files, 1):
        print(f"\n[{i}/{len(pdf_files)}]", end=' ')
        
        if procesar_archivo(pdf_path, output_dir):
            resultados['exitosos'] += 1
        else:
            resultados['fallidos'] += 1
    
    end_time = datetime.now()
    duration = (end_time - start_time).total_seconds()
    
    # Summary
    print()
    print("=" * 70)
    print("📊 Batch Processing Summary")
    print("=" * 70)
    print(f"Total files: {len(pdf_files)}")
    print(f"Successful: {resultados['exitosos']}")
    print(f"Failed: {resultados['fallidos']}")
    print(f"Duration: {duration:.1f} seconds")
    print(f"Average: {duration/len(pdf_files):.1f} seconds per file")
    print()
    print(f"📝 Log file: {log_filename}")
    print(f"📁 Output files: {output_dir.absolute()}")
    print("=" * 70)
    
    return 0 if resultados['fallidos'] == 0 else 1


if __name__ == "__main__":
    try:
        sys.exit(main())
    except KeyboardInterrupt:
        print("\n⚠️  Batch processing interrupted by user")
        sys.exit(130)
