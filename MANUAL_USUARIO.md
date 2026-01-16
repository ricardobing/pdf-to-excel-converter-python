# Extractor de Aeronaves ANAC - PDF a Excel

## Manual de Usuario

### Descripción
Esta aplicación extrae automáticamente los datos de aeronaves registradas desde archivos PDF del ANAC (Administración Nacional de Aviación Civil) y genera un archivo Excel estructurado con la información.

### Datos Extraídos
La aplicación extrae los siguientes campos de cada aeronave:
- **MATRÍCULA**: Código de identificación (LV-XXX)
- **MARCA**: Fabricante de la aeronave
- **MODELO**: Modelo específico
- **FECHA DE MATRICULACIÓN**: Fecha de registro
- **NRO DE SERIE**: Número de serie del fabricante
- **TITULAR REGISTRAL**: Propietario registrado
- **DOMICILIO**: Dirección del titular
- **CUIT**: Número de CUIT del titular
- **EMAIL**: Correo electrónico de contacto
- **TELÉFONO**: Número de teléfono

---

## Instrucciones de Uso

### Para Usuarios (Ejecutable)

#### 1. Ejecutar la Aplicación
- Haga doble clic en `ExtractorAeronaves.exe`
- No requiere instalación de Python ni dependencias

#### 2. Seleccionar Archivo PDF
- Haga clic en el botón **"Seleccionar PDF"**
- Navegue hasta la ubicación de su archivo PDF del ANAC
- Seleccione el archivo y haga clic en "Abrir"

#### 3. Definir Archivo de Salida
- Haga clic en el botón **"Guardar como"**
- Elija la carpeta donde desea guardar el Excel
- Ingrese el nombre deseado para el archivo
- Haga clic en "Guardar"

**Nota**: Si no define un archivo de salida, la aplicación sugerirá automáticamente un nombre basado en el PDF de entrada.

#### 4. Procesar el Archivo
- Haga clic en el botón **"PROCESAR ARCHIVO"**
- La barra de progreso mostrará el avance del procesamiento
- El área de registro mostrará información detallada del proceso
- Espere a que aparezca el mensaje de confirmación

#### 5. Verificar Resultados
- Una vez completado, se mostrará un mensaje con:
  - Número de registros procesados
  - Nombre del archivo generado
- Abra el archivo Excel para verificar los datos extraídos

---

## Requisitos del Sistema

- **Sistema Operativo**: Windows 7 o superior
- **Memoria RAM**: Mínimo 2 GB (recomendado 4 GB para archivos grandes)
- **Espacio en Disco**: Suficiente para el archivo Excel de salida
- **Formato de Entrada**: PDF del listado de aeronaves del ANAC

---

## Características

### Procesamiento Masivo
- ✅ Capaz de procesar archivos con más de 1,000 páginas
- ✅ Múltiples secciones por página (3-4 aeronaves por página)
- ✅ Procesamiento automático sin intervención del usuario

### Extracción Inteligente
- ✅ Reconocimiento automático de patrones de datos
- ✅ Limpieza y normalización de información
- ✅ Manejo de diferentes formatos de fecha
- ✅ Validación de CUIT, emails y teléfonos

### Interfaz Amigable
- ✅ Interfaz gráfica intuitiva en español
- ✅ Barra de progreso visual
- ✅ Registro de actividad en tiempo real
- ✅ Mensajes de error descriptivos

### Formato de Salida
- ✅ Excel con formato profesional
- ✅ Encabezados resaltados
- ✅ Columnas auto-ajustadas
- ✅ Compatible con Microsoft Excel y LibreOffice

---

## Resolución de Problemas

### La aplicación no se ejecuta
- Verifique que el archivo `ExtractorAeronaves.exe` no esté bloqueado por Windows
- Haga clic derecho > Propiedades > Desbloquear (si aparece la opción)
- Si su antivirus lo bloquea, agregue una excepción

### El archivo PDF no se procesa correctamente
- Verifique que el PDF sea el formato oficial del ANAC
- Asegúrese de que el PDF no esté protegido con contraseña
- Compruebe que el PDF contiene texto (no es una imagen escaneada)

### Faltan datos en el Excel
- Algunos campos pueden estar vacíos si no están en el PDF original
- Revise el registro de actividad para ver si hay advertencias
- El formato del PDF debe coincidir con el estándar del ANAC

### La aplicación se cierra inesperadamente
- Verifique que tiene suficiente memoria RAM disponible
- Cierre otras aplicaciones para liberar recursos
- Para archivos muy grandes (>2000 páginas), considere dividir el PDF

### Error de "Archivo en uso"
- Cierre el archivo Excel si está abierto en otra aplicación
- Elija una ubicación diferente o un nombre diferente para el archivo de salida

---

## Para Desarrolladores

### Requisitos
```bash
Python 3.8 o superior
pip install -r requirements.txt
```

### Ejecutar desde Código Fuente
```bash
python interfaz_gui.py
```

### Construir Ejecutable
```bash
construir_ejecutable.bat
```

El ejecutable se generará en la carpeta `dist/`

### Estructura del Proyecto
```
pdf-excel/
├── extractor_aeronaves.py   # Lógica de extracción
├── interfaz_gui.py           # Interfaz gráfica
├── requirements.txt          # Dependencias Python
├── extractor.spec            # Configuración PyInstaller
├── construir_ejecutable.bat  # Script de construcción
└── MANUAL_USUARIO.md         # Este archivo
```

---

## Soporte Técnico

### Información de Contacto
Para reportar problemas o sugerencias, contacte al desarrollador.

### Versión
- **Versión**: 1.0
- **Fecha**: Diciembre 2025
- **Compatible con**: Windows 7/8/10/11

---

## Licencia y Derechos

Esta aplicación ha sido desarrollada para facilitar el procesamiento de información pública del ANAC.

**Uso**: Exclusivamente para procesamiento de datos públicos del ANAC
**Distribución**: Permitida con fines educativos y administrativos

---

## Notas Importantes

⚠️ **Privacidad**: Esta aplicación NO envía datos a internet. Todo el procesamiento es local.

⚠️ **Exactitud**: Verifique siempre los datos extraídos contra el PDF original. La extracción automática puede tener limitaciones con formatos no estándar.

⚠️ **Rendimiento**: Para archivos de más de 1000 páginas, el procesamiento puede tomar varios minutos. Sea paciente y no cierre la aplicación durante el proceso.

⚠️ **Backups**: Mantenga siempre una copia del PDF original como respaldo.

---

**¡Gracias por usar el Extractor de Aeronaves ANAC!**
