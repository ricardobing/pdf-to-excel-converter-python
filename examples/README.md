# Examples Directory

This directory contains example files and usage demonstrations for the PDF to Excel Converter.

## Contents

### 1. `basic_usage.py`
Simple example showing basic extraction workflow.

```python
from extractor_aeronaves import ExtractorAeronaves

# Initialize extractor
extractor = ExtractorAeronaves()

# Process PDF
extractor.procesar_pdf("sample_aircraft_data.pdf")

# Generate Excel
extractor.generar_excel("output.xlsx")

print(f"✓ Extracted {len(extractor.datos_extraidos)} aircraft records")
```

### 2. `advanced_usage.py`
Advanced example with custom callbacks and error handling.

### 3. `batch_processing.py`
Process multiple PDF files in a directory.

## Sample Data

Due to file size limitations, sample PDF files are not included in this repository.

### How to Test

1. **Get Sample Data**: 
   - Download sample aircraft registry PDFs from ANAC official website
   - Or use your own PDF files with similar format

2. **Run Examples**:
   ```bash
   cd examples
   python basic_usage.py
   ```

3. **Expected Output**:
   - Progress updates in console
   - Excel file with extracted data
   - Log file with processing details

## Common Use Cases

### Extract and Filter Data

```python
from extractor_aeronaves import ExtractorAeronaves

extractor = ExtractorAeronaves()
extractor.procesar_pdf("aircraft_registry.pdf")

# Filter by manufacturer
boeing_aircraft = [
    datos for datos in extractor.datos_extraidos 
    if 'BOEING' in datos['MARCA'].upper()
]

print(f"Found {len(boeing_aircraft)} Boeing aircraft")
```

### Progress Tracking

```python
def mi_callback_progreso(pagina_actual, total_paginas):
    porcentaje = (pagina_actual / total_paginas) * 100
    print(f"Processing: {porcentaje:.1f}% ({pagina_actual}/{total_paginas})")

extractor = ExtractorAeronaves()
extractor.procesar_pdf("large_file.pdf", callback_progreso=mi_callback_progreso)
```

### Error Handling

```python
import logging

logging.basicConfig(level=logging.DEBUG)

try:
    extractor = ExtractorAeronaves()
    
    if extractor.procesar_pdf("input.pdf"):
        if extractor.generar_excel("output.xlsx"):
            print("✓ Success!")
        else:
            print("✗ Error generating Excel")
    else:
        print("✗ Error processing PDF")
        
except Exception as e:
    print(f"✗ Unexpected error: {e}")
```

## Output Format

The generated Excel file will have the following structure:

| MATRICULA | MARCA  | MODELO  | FECHA DE MATRICULACION | NRO DE SERIE | TITULAR REGISTRAL | DOMICILIO | CUIT | EMAIL | TELEFONO |
|-----------|--------|---------|------------------------|--------------|-------------------|-----------|------|-------|----------|
| LV-AGC    | BOEING | 737-241 | 17-DEC-03              | 21005        | SOUTHERN WINDS SA | ...       | ...  | ...   | ...      |

## Tips

- **Large Files**: For PDFs over 1000 pages, processing may take several minutes
- **Memory**: Ensure sufficient RAM (recommended 4GB+) for large files
- **Validation**: Always verify extracted data for accuracy
- **Backup**: Keep original PDF files as backup

## Troubleshooting

### Issue: No data extracted
- **Solution**: Check PDF format and text encoding
- **Verify**: PDF contains searchable text (not scanned images)

### Issue: Incomplete data
- **Solution**: Review regex patterns in `extractor_aeronaves.py`
- **Adjust**: Customize patterns for your specific PDF format

### Issue: Slow processing
- **Solution**: Process PDF in smaller chunks or use more powerful hardware
- **Optimize**: Remove unnecessary logging for production use

## Need Help?

- Review the [Main README](../README.md)
- Check [Issues](https://github.com/ricardobing/pdf-to-excel-converter-python/issues)
- Read [Contributing Guidelines](../CONTRIBUTING.md)
