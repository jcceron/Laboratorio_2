from fastapi import FastAPI, HTTPException
from fastapi.staticfiles import StaticFiles
from fastapi.middleware.cors import CORSMiddleware
import analysis_logic
import os

from typing import Optional

app = FastAPI(
    title="API de Análisis de Contratos",
    description="Servicio para analizar contratos públicos de Colombia usando IA.",
    version="1.0.0"
)

# --- Middlewares ---
# Permite que el frontend (en otro origen) se comunique con este backend.
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Permite todas las fuentes, para desarrollo. En producción, sé más restrictivo.
    allow_credentials=True,
    allow_methods=["*"],  # Permite todos los métodos (GET, POST, etc.)
    allow_headers=["*"],  # Permite todas las cabeceras.
)

# --- Rutas de la API ---
@app.get("/api/analyze", summary="Ejecuta el análisis completo de contratos")
async def analyze_contracts_endpoint(start_date: Optional[str] = None):
    """
    Inicia el proceso de extracción, análisis con IA y generación de reporte en audio.
    - **start_date**: Fecha opcional para filtrar contratos (formato YYYY-MM-DD).
    - **Extracción**: Obtiene datos de contratos de datos.gov.co.
    - **Análisis**: Clasifica una muestra de contratos usando OpenAI.
    - **Gráfica**: Genera una gráfica de distribución de categorías.
    - **Análisis de Gráfica**: Envía la gráfica a un modelo de visión para obtener insights.
    - **Reporte**: Genera un resumen y un archivo de audio con toda la información.
    
    Retorna un JSON con el resumen, los resultados, la URL de la gráfica y la URL del audio.
    """
    try:
        result = analysis_logic.run_full_analysis(start_date=start_date)
        # Añadimos el prefijo del servidor estático a las URLs
        result['audio_file_url'] = f"/static/{result['audio_file_url']}"
        result['graph_image_url'] = f"/static/{result['graph_image_url']}"
        return result
    except Exception as e:
        print(f"Ocurrió un error en el endpoint /api/analyze: {e}")
        raise HTTPException(status_code=500, detail=f"Error interno del servidor: {e}")

@app.get("/", summary="Endpoint raíz de bienvenida")
def read_root():
    """Mensaje de bienvenida para verificar que el servidor está funcionando."""
    return {"message": "Bienvenido al API del Analizador de Contratos."}

# --- Montaje de Archivos Estáticos ---
# Sirve los archivos de audio generados para que el frontend pueda acceder a ellos.
# La ruta '/static' en la URL se mapeará a la carpeta 'backend/' en el servidor.
# Ejemplo: una petición a '/static/generated_audio/informe.mp3' servirá el archivo 'backend/generated_audio/informe.mp3'.
app.mount("/static", StaticFiles(directory="."), name="static")
