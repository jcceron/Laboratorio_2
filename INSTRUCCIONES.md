# Objetivo del Proyecto

Desarrollar una aplicación web inteligente que automatiza el análisis de la contratación pública en Colombia. La herramienta permite a los consultores y analistas extraer contratos desde una fecha específica, los clasifica automáticamente usando inteligencia artificial, y genera una visualización de datos en forma de gráfica. Posteriormente, un modelo de IA multimodal analiza esta gráfica para proveer conclusiones expertas. Todos los hallazg se presentan en una interfaz web interactiva y se consolidan en un reporte final disponible en formato de texto y audio.

---

# Guía de Instalación y Ejecución

Sigue estos pasos para poner en marcha el proyecto en tu entorno local.

## 1. Prerrequisitos

-   Tener instalado Python 3.10 o superior.
-   Tener una cuenta y clave de API de [OpenAI](https://openai.com/api/).
-   Tener una cuenta y clave de API de [ElevenLabs](https://elevenlabs.io/).

## 2. Pasos de Configuración

### a. Clona el repositorio (si es un proyecto git) o descarga los archivos.

### b. Configura el Backend:

1.  **Navega a la carpeta del backend:**
    ```bash
    cd backend
    ```
2.  **Crea un entorno virtual (altamente recomendado):**
    ```bash
    # En macOS/Linux
    python3 -m venv venv
    source venv/bin/activate

    # En Windows
    python -m venv venv
    venv\Scripts\activate
    ```
3.  **Instala las dependencias de Python:**
    ```bash
    pip install -r requirements.txt
    ```
4.  **Crea el archivo `.env` para tus claves API:**
    -   Dentro de la carpeta `backend`, crea un archivo llamado `.env`.
    -   Añade las claves de la siguiente manera:
        ```
        OPENAI_API_KEY="sk-proj-..."
        ELEVENLABS_API_KEY="sk_1539bc5baa7d84041d0f2db61e33e1c0cf2fa25e14c9ee9c"
        
        ```

### c. Configura el Frontend:

-   No se requiere ninguna instalación. Los archivos HTML, CSS y JS son estáticos.

## 3. Cómo Ejecutar la Aplicación

1.  **Inicia el Servidor Backend:**
    -   Asegúrate de estar en la carpeta `backend/` y de que tu entorno virtual esté activado.
    -   Ejecuta el siguiente comando para iniciar el servidor:
        ```bash
        uvicorn main:app --reload
        ```
    -   **Nota para usuarios de Windows/PowerShell:** Si recibes un error indicando que el término 'uvicorn' no se reconoce, es un problema común. Utiliza el siguiente comando en su lugar, que es más robusto:
        ```powershell
        python -m uvicorn main:app --reload
        ```
    -   El servidor estará disponible en `http://127.0.0.1:8000`. El flag `--reload` hace que el servidor se reinicie automáticamente si haces cambios en el código.

2.  **Abre la Interfaz Web:**
    -   En tu explorador de archivos, navega a la carpeta `frontend/`.
    -   Abre el archivo `index.html` directamente en tu navegador web (Firefox, Chrome, etc.).

3.  **Uso:**
    -   Haz clic en el botón "Iniciar Análisis".
    -   Espera a que el proceso termine. Verás un mensaje de estado.
    -   Al finalizar, aparecerá un resumen del análisis y un reproductor de audio con el reporte.
