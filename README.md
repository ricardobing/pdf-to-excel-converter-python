# 📄 PDF to Excel Converter - Aircraft Data Extractor

![Python Version](https://img.shields.io/badge/python-3.8%2B-blue.svg)
![License](https://img.shields.io/badge/license-MIT-green.svg)
![Platform](https://img.shields.io/badge/platform-Windows%20%7C%20Linux%20%7C%20macOS-lightgrey.svg)
![Status](https://img.shields.io/badge/status-active-success.svg)

> **Automatic extraction of aircraft data from PDF documents to structured Excel files**

A Python-based desktop application that intelligently extracts aircraft registration data from ANAC (National Civil Aviation Administration) PDF documents and generates formatted Excel spreadsheets. Perfect for aviation data management and regulatory compliance.

## 🎯 Key Features

- ✅ **Batch Processing**: Handle large PDF files (1000+ pages) efficiently
- ✅ **Intelligent Extraction**: Advanced regex patterns for accurate data parsing
- ✅ **GUI Interface**: User-friendly desktop application built with Tkinter
- ✅ **Professional Output**: Formatted Excel files with styling and proper column widths
- ✅ **Real-time Progress**: Live progress bar and activity logging
- ✅ **Standalone Executable**: Distributable Windows .exe (no Python installation required)
- ✅ **Multi-record Support**: Extracts 3-4 records per page automatically

## 📸 Screenshots

### Main Interface
```
┌──────────────────────────────────────────────────┐
│     Extractor de Aeronaves ANAC - PDF to Excel   │
│                                                   │
│  1. Select PDF file:                             │
│     [___________________________] [Browse...]     │
│                                                   │
│  2. Output Excel file:                           │
│     [___________________________] [Save as...]    │
│                                                   │
│          [    PROCESS FILE    ]                  │
│                                                   │
│  Progress: ████████████░░░░░░░░ 65%             │
│  Log: Processing page 650/1000...               │
└──────────────────────────────────────────────────┘
```

## 📋 Extracted Data Fields

The application automatically extracts and structures the following information:

| Field | Description | Example |
|-------|-------------|---------|
| **Registration** | Aircraft registration number | LV-AGC |
| **Brand** | Aircraft manufacturer | BOEING |
| **Model** | Aircraft model | 737-241 |
| **Registration Date** | Date of registration | 17-DEC-03 |
| **Serial Number** | Aircraft serial number | 21005 |
| **Registered Owner** | Legal owner name | SOUTHERN WINDS SA |
| **Address** | Owner's address | SUIPACHA N°1111 |
| **Tax ID (CUIT)** | Tax identification number | 30688937384 |
| **Email** | Contact email | info@example.com |
| **Phone** | Contact phone | 1145678900 |

## 🚀 Quick Start

### Prerequisites

- Python 3.8 or higher
- pip (Python package installer)

### Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/ricardobing/pdf-to-excel-converter-python.git
   cd pdf-to-excel-converter-python
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Run the application**
   ```bash
   python interfaz_gui.py
   ```

### Using the Standalone Executable (Windows)

1. Download the latest release from [Releases](https://github.com/ricardobing/pdf-to-excel-converter-python/releases)
2. Extract the ZIP file
3. Double-click `ExtractorAeronaves.exe`
4. No Python installation required!

## 💻 Usage

### GUI Mode (Recommended)

1. Launch the application
2. Click **"Select PDF"** to choose your input PDF file
3. Click **"Save as"** to specify the output Excel file location
4. Click **"PROCESS FILE"** to start extraction
5. Monitor progress in real-time
6. Open the generated Excel file when complete

### Command Line Mode

```python
from extractor_aeronaves import ExtractorAeronaves

# Initialize extractor
extractor = ExtractorAeronaves()

# Process PDF
extractor.procesar_pdf("input.pdf")

# Generate Excel
extractor.generar_excel("output.xlsx")

print(f"Extracted {len(extractor.datos_extraidos)} records")
```

### Testing

Run the test script to verify functionality:

```bash
python test_extractor.py
```

## 🏗️ Project Structure

```
pdf-to-excel-converter/
│
├── extractor_aeronaves.py    # Core extraction engine
├── interfaz_gui.py            # GUI application
├── test_extractor.py          # Unit tests
├── requirements.txt           # Python dependencies
├── extractor.spec             # PyInstaller configuration
│
├── construir_ejecutable.bat   # Build script (Windows)
├── preparar_paquete.bat       # Package script
│
├── README.md                  # This file
├── LICENSE                    # MIT License
├── .gitignore                # Git ignore rules
│
├── MANUAL_USUARIO.md          # User manual (Spanish)
├── GUIA_CONSTRUCCION.md       # Build guide (Spanish)
└── EJEMPLO_FLUJO.md           # Workflow examples (Spanish)
```

## 🛠️ Technology Stack

| Technology | Purpose |
|------------|---------|
| ![Python](https://img.shields.io/badge/Python-3776AB?style=flat&logo=python&logoColor=white) | Core programming language |
| ![PyMuPDF](https://img.shields.io/badge/PyMuPDF-1.23.8-orange) | PDF text extraction |
| ![OpenPyXL](https://img.shields.io/badge/OpenPyXL-3.1.2-green) | Excel file generation |
| ![Tkinter](https://img.shields.io/badge/Tkinter-GUI-blue) | Desktop GUI framework |
| ![PyInstaller](https://img.shields.io/badge/PyInstaller-Packaging-yellow) | Executable creation |

### Core Libraries

- **PyMuPDF (fitz)**: Fast and efficient PDF parsing
- **openpyxl**: Excel file creation with formatting
- **tkinter**: Cross-platform GUI development
- **re (regex)**: Advanced pattern matching for data extraction
- **logging**: Comprehensive activity logging

## 🔧 Building Executable

### Windows

```bash
# Automatic build
construir_ejecutable.bat

# Manual build
pip install pyinstaller
pyinstaller --clean extractor.spec
```

The executable will be created in `dist/ExtractorAeronaves.exe`

### Creating Distribution Package

```bash
preparar_paquete.bat
```

This creates a client-ready package in `PAQUETE_CLIENTE/` with:
- Standalone executable
- User manual
- Quick start guide
- README documentation

## 🎯 Use Cases

- **Aviation Authorities**: Manage aircraft registration databases
- **Airlines**: Track fleet information and compliance
- **Data Migration**: Convert legacy PDF reports to modern Excel format
- **Regulatory Compliance**: Maintain structured aircraft records
- **Research**: Analyze aviation data trends

## 🗺️ Roadmap

- [ ] **v2.0 - Enhanced Features**
  - [ ] Support for multiple PDF formats
  - [ ] Export to CSV and JSON formats
  - [ ] Advanced filtering and search
  - [ ] Multi-language support (English, Portuguese)
  
- [ ] **v2.1 - Cloud Integration**
  - [ ] Cloud storage integration (Google Drive, Dropbox)
  - [ ] Web-based interface
  - [ ] RESTful API
  
- [ ] **v2.2 - Advanced Analysis**
  - [ ] Data visualization dashboard
  - [ ] Automated data validation
  - [ ] Duplicate detection
  - [ ] Export to database (SQLite, PostgreSQL)

## 🤝 Contributing

Contributions are welcome! Please see [CONTRIBUTING.md](CONTRIBUTING.md) for guidelines.

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## 📝 Code Quality

- **Type Hints**: Modern Python type annotations
- **Docstrings**: Comprehensive documentation
- **Logging**: Detailed activity tracking
- **Error Handling**: Robust exception management
- **Clean Code**: Following PEP 8 style guide

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 👤 Author

**Ricardo Bing**

- GitHub: [@ricardobing](https://github.com/ricardobing)
- LinkedIn: [Ricardo Bing](https://linkedin.com/in/ricardobing)

## 🙏 Acknowledgments

- ANAC (National Civil Aviation Administration) for data format standards
- PyMuPDF team for excellent PDF parsing capabilities
- OpenPyXL contributors for Excel file support

## 📞 Support

- 📧 Email: [your.email@example.com](mailto:your.email@example.com)
- 🐛 Issues: [GitHub Issues](https://github.com/ricardobing/pdf-to-excel-converter-python/issues)
- 💬 Discussions: [GitHub Discussions](https://github.com/ricardobing/pdf-to-excel-converter-python/discussions)

---

<div align="center">

**If you find this project useful, please consider giving it a ⭐️**

Made with ❤️ by Ricardo Bing

</div>
- Ejecución en hilos separados para no bloquear la UI

## Notas para el Cliente

### Ventajas del Ejecutable
- ✅ No requiere instalar Python
- ✅ No requiere instalar librerías
- ✅ Un solo archivo .exe
- ✅ Funciona en Windows 7, 8, 10 y 11
- ✅ Portable (puede ejecutarse desde USB)

### Limitaciones
- Solo funciona en Windows
- El PDF debe ser del formato estándar del ANAC
- No procesa PDFs escaneados como imágenes
- Requiere que el PDF contenga texto seleccionable

## Soporte y Mantenimiento

### Archivos LOG
La aplicación genera logs en la interfaz durante el procesamiento. Si hay errores, revisar estos mensajes.

### Actualización
Para actualizar la aplicación:
1. Modificar el código fuente
2. Ejecutar `construir_ejecutable.bat` nuevamente
3. Distribuir el nuevo `ExtractorAeronaves.exe`

## Pruebas

### Datos de Prueba
Se proporcionan capturas de ejemplo del PDF del ANAC en las imágenes adjuntas.

### Verificación
Después de procesar, verificar:
- Número de registros extraídos coincide con el PDF
- Los campos están correctamente poblados
- El formato del Excel es legible y profesional

## Rendimiento

### Archivos Pequeños (< 100 páginas)
- Tiempo estimado: 1-2 minutos

### Archivos Medianos (100-500 páginas)
- Tiempo estimado: 3-8 minutos

### Archivos Grandes (500-1500 páginas)
- Tiempo estimado: 10-25 minutos

*Los tiempos varían según la velocidad del procesador y memoria RAM disponible*

## Próximas Mejoras (Opcional)

- [ ] Soporte para PDFs escaneados (OCR)
- [ ] Validación de datos extraídos
- [ ] Exportación a otros formatos (CSV, JSON)
- [ ] Procesamiento por lotes de múltiples PDFs
- [ ] Interfaz en inglés
- [ ] Versión para macOS y Linux

## Contacto

Para consultas, soporte técnico o personalizaciones, contactar al desarrollador.

---

**Versión**: 1.0  
**Fecha**: Diciembre 2025  
**Desarrollado para**: Procesamiento de listados del ANAC Argentina
