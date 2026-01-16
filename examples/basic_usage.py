"""
Basic Usage Example - PDF to Excel Converter
=============================================

This example demonstrates the simplest way to use the extractor.
"""

from extractor_aeronaves import ExtractorAeronaves
from pathlib import Path


def main():
    """Basic extraction workflow"""
    
    print("=" * 60)
    print("PDF to Excel Converter - Basic Example")
    print("=" * 60)
    print()
    
    # File paths
    pdf_input = "sample_aircraft_data.pdf"  # Replace with your PDF file
    excel_output = "extracted_data.xlsx"
    
    # Check if input file exists
    if not Path(pdf_input).exists():
        print(f"❌ Error: File '{pdf_input}' not found")
        print(f"   Please place a PDF file in this directory")
        return
    
    # Initialize extractor
    print(f"📄 Processing: {pdf_input}")
    extractor = ExtractorAeronaves()
    
    # Process PDF
    print("🔄 Extracting data from PDF...")
    success = extractor.procesar_pdf(pdf_input)
    
    if not success:
        print("❌ Error processing PDF file")
        return
    
    # Display results
    num_records = len(extractor.datos_extraidos)
    print(f"✅ Extracted {num_records} aircraft records")
    
    # Generate Excel file
    print(f"📊 Generating Excel file: {excel_output}")
    if extractor.generar_excel(excel_output):
        print(f"✅ Excel file created successfully!")
        print(f"   Location: {Path(excel_output).absolute()}")
    else:
        print("❌ Error generating Excel file")
        return
    
    # Display sample data
    if num_records > 0:
        print()
        print("-" * 60)
        print("Sample of extracted data (first record):")
        print("-" * 60)
        
        primer_registro = extractor.datos_extraidos[0]
        for campo, valor in primer_registro.items():
            print(f"{campo:25s}: {valor}")
    
    print()
    print("=" * 60)
    print("✅ Process completed successfully!")
    print("=" * 60)


if __name__ == "__main__":
    main()
