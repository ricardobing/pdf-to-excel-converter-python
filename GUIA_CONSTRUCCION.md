# Guía de Construcción y Entrega

## Para el Desarrollador

### Paso 1: Construir el Ejecutable

1. Abrir PowerShell o CMD en la carpeta del proyecto
2. Ejecutar:
   ```
   construir_ejecutable.bat
   ```
3. Esperar a que finalice (puede tomar 2-5 minutos)
4. El ejecutable se generará en `dist\ExtractorAeronaves.exe`

### Paso 2: Preparar Paquete para el Cliente

1. Una vez construido el ejecutable, ejecutar:
   ```
   preparar_paquete.bat
   ```
2. Se creará la carpeta `PAQUETE_CLIENTE` con todos los archivos necesarios

### Paso 3: Entregar al Cliente

**Opción A: Carpeta Comprimida**
1. Comprimir la carpeta `PAQUETE_CLIENTE` en un archivo ZIP
2. Enviar el archivo ZIP al cliente
3. El cliente debe descomprimirlo y ejecutar `ExtractorAeronaves.exe`

**Opción B: Carpeta Compartida**
1. Subir la carpeta `PAQUETE_CLIENTE` a OneDrive, Google Drive, etc.
2. Compartir el enlace con el cliente
3. El cliente descarga y ejecuta `ExtractorAeronaves.exe`

---

## Contenido del Paquete Cliente

```
PAQUETE_CLIENTE/
├── ExtractorAeronaves.exe          # Aplicación ejecutable
├── MANUAL_USUARIO.md               # Manual completo
├── INSTRUCCIONES_RAPIDAS.txt       # Guía rápida
├── README.md                       # Información del proyecto
└── LEAME.txt                       # Instrucciones de inicio
```

---

## Instrucciones para el Cliente

Incluir el siguiente mensaje al enviar:

---

**Asunto**: Extractor de Aeronaves ANAC - Aplicación lista para usar

Estimado/a [Cliente],

Adjunto encontrará la aplicación "Extractor de Aeronaves ANAC" que convierte archivos PDF del ANAC a formato Excel.

**Contenido del paquete:**
- ExtractorAeronaves.exe (aplicación principal)
- Manual completo de usuario
- Instrucciones rápidas de uso

**Inicio rápido:**
1. Extraer el archivo ZIP
2. Hacer doble clic en ExtractorAeronaves.exe
3. Seleccionar su archivo PDF
4. Elegir ubicación para el Excel
5. Clic en "PROCESAR ARCHIVO"

**Características:**
✅ No requiere instalación de Python
✅ Funciona en Windows 7/8/10/11
✅ Procesa archivos de más de 1,000 páginas
✅ Interfaz gráfica en español
✅ Extracción automática de todos los campos

**Nota importante:** Para archivos grandes (como el de 1,256 páginas), el procesamiento puede tomar entre 15-25 minutos. Es normal, sea paciente y no cierre la aplicación.

Si tiene alguna pregunta o problema, consulte el MANUAL_USUARIO.md incluido o contácteme.

Saludos cordiales,
[Su nombre]

---

## Verificación Pre-entrega

Antes de entregar al cliente, verificar:

- [ ] El ejecutable funciona correctamente
- [ ] Se probó con un PDF de ejemplo
- [ ] El Excel generado tiene el formato correcto
- [ ] Todos los documentos están incluidos
- [ ] El archivo ZIP no está corrupto
- [ ] El tamaño del ejecutable es razonable (~30-50 MB)

---

## Solución de Problemas Comunes

### Error: "No se reconoce como comando interno"
- Asegurarse de tener Python instalado y en el PATH
- Reinstalar Python y marcar "Add to PATH"

### Error de PyInstaller
- Actualizar PyInstaller: `pip install --upgrade pyinstaller`
- Limpiar cache: `pyinstaller --clean extractor.spec`

### Ejecutable muy grande (>100 MB)
- Es normal, incluye Python y todas las librerías
- Para reducir tamaño, usar `upx=True` en el .spec

### Antivirus bloquea el ejecutable
- Es común con ejecutables de PyInstaller
- Agregar excepción en el antivirus
- O enviar al cliente con instrucciones de desbloqueo

---

## Actualizaciones Futuras

Si necesita actualizar la aplicación:

1. Modificar el código fuente (extractor_aeronaves.py o interfaz_gui.py)
2. Actualizar número de versión en los archivos
3. Ejecutar `construir_ejecutable.bat` nuevamente
4. Ejecutar `preparar_paquete.bat`
5. Enviar el nuevo paquete al cliente

---

## Contacto de Soporte

Proporcionar al cliente un medio de contacto para:
- Reportar errores
- Solicitar mejoras
- Consultas sobre uso
- Problemas técnicos

---

**Última actualización**: Diciembre 2025
