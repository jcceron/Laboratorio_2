import os
from dotenv import load_dotenv
from elevenlabs.client import ElevenLabs

# --- 1. Cargar la clave de API ---
print("Paso 1: Cargando variables de entorno del archivo .env...")
load_dotenv()
ELEVENLABS_API_KEY = os.environ.get("ELEVENLABS_API_KEY")

if not ELEVENLABS_API_KEY or "TU_CLAVE" in ELEVENLABS_API_KEY:
    print("\nERROR: La clave de API de ElevenLabs no está configurada correctamente en el archivo .env")
    exit()

print("Paso 1: Clave de API encontrada.")

try:
    # --- 2. Inicializar el cliente ---
    print("\nPaso 2: Inicializando el cliente de ElevenLabs...")
    client = ElevenLabs(api_key=ELEVENLABS_API_KEY)
    print("Paso 2: Cliente de ElevenLabs inicializado.")

    # --- 3. Definir el texto y la voz ---
    text_to_speak = "Hola, esta es una prueba de audio para verificar la calidad del sonido."
    voice_id = "pNInz6obpgDQGcFmaJgB" # Voz "Adam"
    output_filename = "test_audio.mp3"

    print(f"\nPaso 3: Solicitando audio para el texto: '{text_to_speak}'")

    # --- 4. Generar el audio ---
    print("\nPaso 4: Llamando a la API de ElevenLabs para generar el audio...")
    audio_generator = client.text_to_speech.convert(
        voice_id=voice_id,
        text=text_to_speak,
        model_id="eleven_multilingual_v2",
        output_format="mp3_44100_128" # Solicitando explícitamente formato de alta calidad
    )

    print("Paso 4: Audio recibido como un stream (generador).")

    # --- 5. Ensamblar y guardar el archivo ---
    print("\nPaso 5: Ensamblando los datos del audio y guardando el archivo...")
    audio_data = b".".join(audio_generator)

    with open(output_filename, "wb") as f:
        f.write(audio_data)

    print("-" * 50)
    print(f"¡ÉXITO! El archivo de audio se ha guardado como '{output_filename}'")
    print("Por favor, abre este archivo directamente y comprueba si el sonido es claro.")
    print("-" * 50)

except Exception as e:
    print(f"\n--- OCURRIÓ UN ERROR DURANTE LA PRUEBA ---")
    print(f"Error: {e}")
    print("Esto sugiere un problema con la clave de API, la conexión o los parámetros enviados.")
