# Visor de la Imagen Astronómica del Día (NASA APOD)

Una aplicación web desarrollada en Python con Flask que consume la API APOD (Astronomy Picture of the Day) de la NASA. Presenta un diseño inmersivo del espacio exterior, con navegación histórica y animaciones de estrellas creadas con la API Canvas de HTML5.

## Características

- Visualización diaria de la foto o el video del día.
- Animación de estrellas en el fondo generada matemáticamente por JS en tiempo real.
- Navegación temporal desde el inicio de la API (16 de junio de 1995) hasta el día actual.
- Soporte para visualización de elementos multimedia mixtos (imágenes y videos de YouTube/Vimeo en iframes).
- Galería rápida navegable para visualizar los últimos 7 días.

## Instrucciones de Instalación

1. Asegúrate de tener **Python 3.8+** instalado en tu sistema.
2. Clona o descarga el repositorio del proyecto.
3. Abre una terminal y navega al directorio del proyecto `VisorNASA`.
4. (Opcional pero recomendado) Crea un entorno virtual:
   ```bash
   python -m venv venv
   # En Windows:
   venv\Scripts\activate
   # En macOS/Linux:
   source venv/bin/activate
   ```
5. Instala las dependencias:
   ```bash
   pip install -r requirements.txt
   ```

## Obtención de API Key gratuita

1. Dirígete a [api.nasa.gov](https://api.nasa.gov/).
2. Haz scroll hasta la sección **"Generate API Key"**.
3. Rellena el formulario con tu Nombre, Apellido y Correo Electrónico.
4. Haz clic en "Signup". Tu **API Key** se mostrará en pantalla y se enviará a tu correo.

## Ejecución

1. Configura la clave API como variable de entorno (opcional, si no usas esto el sistema funcionará usando una `DEMO_KEY` de uso limitado provista por la NASA).
   
   **En Windows (PowerShell):**
   ```powershell
   $env:NASA_KEY="TU_CLAVE_AQUI"
   ```
   **En Windows (CMD):**
   ```cmd
   set NASA_KEY=TU_CLAVE_AQUI
   ```
   **En macOS/Linux:**
   ```bash
   export NASA_KEY="TU_CLAVE_AQUI"
   ```

2. Ejecuta la aplicación:
   ```bash
   python nasa.py
   ```

3. Abre tu navegador web y ve a [http://127.0.0.1:5000/](http://127.0.0.1:5000/).
