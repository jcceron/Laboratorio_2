import os
import requests
import pandas as pd
from openai import OpenAI
from elevenlabs.client import ElevenLabs
from datetime import datetime
from dotenv import load_dotenv
import matplotlib
matplotlib.use('Agg') # Modo no interactivo para Matplotlib
import matplotlib.pyplot as plt
import seaborn as sns
import base64

# Cargar variables de entorno
load_dotenv()

# --- ID DE VOZ FIJO Y PÚBLICO ---
# Usamos el ID de la voz "Adam", que es estándar y no requiere permisos especiales.
DEFAULT_VOICE_ID = "pNInz6obpgDQGcFmaJgB"

# --- CONFIGURACIÓN DE CLIENTES Y API KEYS ---
try:
    OPENAI_API_KEY = os.environ.get("OPENAI_API_KEY")
    ELEVENLABS_API_KEY = os.environ.get("ELEVENLABS_API_KEY")

    if not OPENAI_API_KEY or "TU_CLAVE" in OPENAI_API_KEY:
        raise ValueError("La clave de API de OpenAI no está configurada.")
    if not ELEVENLABS_API_KEY or "TU_CLAVE" in ELEVENLABS_API_KEY:
        raise ValueError("La clave de API de ElevenLabs no está configurada.")

    client_openai = OpenAI(api_key=OPENAI_API_KEY)
    client_elevenlabs = ElevenLabs(api_key=ELEVENLABS_API_KEY)
    print("Clientes de API inicializados correctamente.")

except Exception as e:
    print(f"Error durante la inicialización: {e}")
    client_openai = None
    client_elevenlabs = None

# --- LÓGICA DE GRÁFICAS ---
def generate_graph(df_classified: pd.DataFrame):
    if df_classified.empty: return None
    plt.style.use('seaborn-v0_8-talk')
    fig, ax = plt.subplots(figsize=(12, 8))
    category_counts = df_classified['categoria'].value_counts()
    sns.barplot(x=category_counts.values, y=category_counts.index, ax=ax, palette="viridis")
    ax.set_title('Distribución de Categorías de Contratos', fontsize=20, pad=20)
    ax.set_xlabel('Cantidad de Contratos', fontsize=14)
    ax.set_ylabel('Categoría', fontsize=14)
    ax.tick_params(axis='x', labelsize=12)
    ax.tick_params(axis='y', labelsize=12)
    for container in ax.containers:
        ax.bar_label(container, fmt='%d', padding=3, fontsize=12)
    plt.tight_layout()
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    graph_path = os.path.join("generated_graphs", f"grafica_{timestamp}.png")
    plt.savefig(graph_path)
    plt.close(fig)
    return graph_path

# --- LÓGICA DE ANÁLISIS DE IMAGEN ---
def analyze_image_with_openai(image_path: str):
    if client_openai is None: raise ConnectionError("OpenAI client not initialized.")
    try:
        with open(image_path, "rb") as image_file:
            base64_image = base64.b64encode(image_file.read()).decode('utf-8')
    except FileNotFoundError:
        return "Error: No se encontró el archivo de la gráfica para analizar."
    prompt_text = "Eres un consultor experto en contratación pública en Colombia. Analiza el siguiente diagrama de barras que muestra la distribución de contratos por categoría. Describe los hallazgos clave en español, identifica las categorías más y menos frecuentes, y ofrece una breve conclusión sobre lo que estos datos podrían implicar. Tu análisis debe ser conciso y directo."
    response = client_openai.chat.completions.create(
        model="gpt-4o",
        messages=[{"role": "user", "content": [{"type": "text", "text": prompt_text}, {"type": "image_url", "image_url": {"url": f"data:image/png;base64,{base64_image}"}}]}] ,
        max_tokens=400,
    )
    return response.choices[0].message.content

# --- LÓGICA DE EXTRACCIÓN DE DATOS ---
def fetch_contracts(start_date: str = None, limit=1000, pages=1):
    dataset_id = "jbjy-vk9h"
    base_url = f"https://www.datos.gov.co/resource/{dataset_id}.json"
    all_contracts = []
    headers = {"User-Agent": "Mozilla/5.0"}
    where_clause = f"fecha_de_firma >= '{start_date}T00:00:00.000'" if start_date else ""
    for i in range(pages):
        params = {"$limit": limit, "$offset": i * limit}
        if where_clause: params["$where"] = where_clause
        try:
            response = requests.get(base_url, params=params, headers=headers)
            response.raise_for_status()
            contracts_page = response.json()
            if not contracts_page: break
            all_contracts.extend(contracts_page)
        except requests.exceptions.RequestException as e:
            print(f"Error en la petición: {e}")
            break
    return pd.DataFrame(all_contracts)

# --- LÓGICA DE CLASIFICACIÓN ---
def classify_and_summarize(df: pd.DataFrame, sample_size=10):
    if client_openai is None: raise ConnectionError("OpenAI client not initialized.")
    if df.empty: return "No se encontraron datos para analizar.", pd.DataFrame()
    if 'objeto_del_contrato' not in df.columns: raise ValueError("DataFrame missing 'objeto_del_contrato'.")
    sample_df = df.dropna(subset=['objeto_del_contrato']).sample(n=min(sample_size, len(df.dropna(subset=['objeto_del_contrato']))), random_state=42)
    classifications = []
    prompt = "Clasifica el siguiente objeto de contrato en una de estas categorías: 'Salud', 'Construcción', 'Tecnología', 'Consultoría', 'Educación', 'Servicios Públicos', 'Transporte', 'Alimentación' o 'Otro'. Responde únicamente con el nombre de la categoría."
    for _, row in sample_df.iterrows():
        try:
            response = client_openai.chat.completions.create(model="gpt-3.5-turbo", messages=[{"role": "system", "content": prompt}, {"role": "user", "content": f"Objeto: {row['objeto_del_contrato']}"}], max_tokens=20, temperature=0.2)
            category = response.choices[0].message.content.strip().replace('.', '')
            classifications.append({'objeto': row['objeto_del_contrato'], 'categoria': category})
        except Exception as e:
            classifications.append({'objeto': row['objeto_del_contrato'], 'categoria': 'Error de API'})
    df_classified = pd.DataFrame(classifications)
    top_categories = df_classified['categoria'].value_counts().nlargest(3).to_dict()
    summary_text = f"Hola, este es tu informe de contratos. El análisis de una muestra de {len(sample_df)} contratos revela que las categorías principales son: {', '.join([f'{cat} con {count} contratos' for cat, count in top_categories.items()])}."
    return summary_text, df_classified

# --- LÓGICA DE AUDIO CON VOZ FIJA ---
def create_audio_report(text: str):
    if client_elevenlabs is None: raise ConnectionError("ElevenLabs client not initialized.")
    try:
        audio_generator = client_elevenlabs.text_to_speech.convert(
            voice_id=DEFAULT_VOICE_ID, # Usar el ID de la voz "Adam"
            text=text,
            model_id="eleven_multilingual_v2",
            output_format="mp3_44100_128" # Solicitar formato de alta calidad
        )
        audio_data = b".".join(audio_generator)
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        audio_file_path = os.path.join("generated_audio", f"informe_{timestamp}.mp3")
        with open(audio_file_path, "wb") as f:
            f.write(audio_data)
        return audio_file_path.replace('\\', '/')
    except Exception as e:
        print(f"Error al generar audio con ElevenLabs: {e}")
        raise

# --- LÓGICA PRINCIPAL ---
def run_full_analysis(start_date: str = None):
    if client_openai is None or client_elevenlabs is None: raise ConnectionError("Los clientes de API no se inicializaron correctamente.")
    df = fetch_contracts(start_date=start_date, limit=1000, pages=1)
    if df.empty: raise RuntimeError("La extracción de datos no devolvió resultados.")
    summary_text, df_classified = classify_and_summarize(df, sample_size=min(20, len(df)))
    graph_path = generate_graph(df_classified)
    if not graph_path: raise RuntimeError("No se pudo generar la gráfica.")
    graph_analysis_text = analyze_image_with_openai(graph_path)
    final_report_text = f"{summary_text} A continuación, el análisis de la distribución de estos contratos. {graph_analysis_text}"
    audio_path = create_audio_report(final_report_text)
    return {
        "summary": summary_text,
        "classification_results": df_classified.to_dict(orient='records'),
        "graph_image_url": graph_path.replace('\\', '/'),
        "graph_analysis": graph_analysis_text,
        "audio_file_url": audio_path
    }
