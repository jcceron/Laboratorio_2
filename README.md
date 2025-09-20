## Laboratorio No. 2, elaborado por el grupo conformado por:
## - María José Garzón Guiral
## - Jean Pierre Henríquez Ebratt
## - Guillermo Alexander Zabala Fernández
## - Juan Carlos Cerón Lombana 

# Analizador de Contratación Pública con IA

## 1. Objetivo del Proyecto

Desarrollar una aplicación web inteligente que automatiza el análisis de la contratación pública en Colombia. La herramienta permite a los consultores y analistas extraer contratos desde una fecha específica, los clasifica automáticamente usando inteligencia artificial, y genera una visualización de datos en forma de gráfica. Posteriormente, un modelo de IA multimodal analiza esta gráfica para proveer conclusiones expertas. Todos los hallazgos se presentan en una interfaz web interactiva y se consolidan en un reporte final disponible en formato de texto y audio, agilizando drásticamente el proceso de obtención de insights a partir de datos públicos.

## 2. Características Principales

-   **Interfaz Web Interactiva**: Un frontend limpio y sencillo donde el usuario puede iniciar el análisis con un solo clic.
-   **Extracción de Datos en Tiempo Real**: Se conecta a la API de `datos.gov.co` para obtener la información más reciente sobre contratos.
-   **Análisis Inteligente**: Utiliza la API de **OpenAI** para leer y clasificar el objeto de los contratos en categorías comprensibles.
-   **Reporte Sonoro**: Genera un resumen del análisis y lo convierte en un archivo de audio `.mp3` utilizando la API de **ElevenLabs**.
-   **Arquitectura Moderna**: Backend basado en FastAPI, desacoplado del frontend, para mayor escalabilidad y mantenibilidad.

## 3. Tecnologías Utilizadas

-   **Backend**:
    -   Python 3.10+
    -   FastAPI (para la creación de la API REST)
    -   Uvicorn (como servidor ASGI para FastAPI)
    -   Pandas (para la manipulación de datos)
    -   Requests (para la extracción de datos)
    -   OpenAI Python Library
    -   ElevenLabs Python Library
    -   python-dotenv (para el manejo de variables de entorno)
-   **Frontend**:
    -   HTML5
    -   CSS3
    -   JavaScript (con Fetch API para las llamadas al backend)

## 4. Instalación y Configuración

Sigue los pasos detallados en el archivo `INSTRUCCIONES.md`.

## 5. Cómo Ejecutar la Aplicación

Consulta el archivo `INSTRUCCIONES.md` para ver la guía paso a paso.
