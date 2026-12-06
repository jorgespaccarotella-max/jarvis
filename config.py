from pathlib import Path

MODEL = "qwen3"
# Ruta absoluta: la base siempre es la misma, sin importar desde dónde se lance.
DB_PATH = str(Path(__file__).resolve().parent / "jarvis_memory.db")
MAX_CYCLES = 6

# Ventana de contexto que se le pide a Ollama. Si no se pasa, Ollama usa una
# ventana chica por defecto y recorta el prompt (empezando por el system prompt).
# En CPU, más grande = más lento. 4096 es rápido; si notás que olvida sus reglas, subilo a 8192.
NUM_CTX = 4096

# Cuántas filas por tabla se le mandan al modelo en cada prompt.
CONTEXT_LIMIT = 15

# True para imprimir el estado cognitivo completo en consola.
DEBUG = False

# False = qwen3 contesta directo, sin 'pensar' antes. En CPU es MUCHO más rápido.
THINK = False

# --- Cerebro en la nube (API de Groq, ver llm_cloud.py) ---
# "cloud" = usa la API (rápido). "ollama" = vuelve al modelo local (lento en CPU).
BACKEND = "cloud"

# Auditorías JSON (extraer estado, evaluar predicciones): modelo rápido.
CLOUD_MODEL_FAST = "openai/gpt-oss-20b"
# Planificador con herramientas (tiene que ser un modelo de Groq que soporte tools).
# Si querés más rápido: "openai/gpt-oss-20b".
CLOUD_MODEL_PLANNER = "openai/gpt-oss-120b"
CLOUD_MAX_TOKENS = 1024

# --- Interrupción por voz ---
# "speakers"   = usás parlantes (hay que hablar más fuerte para cortar a JARVIS; evita que se corte solo)
# "headphones" = usás auriculares (corta apenas hablás)
# "off"        = no se lo puede interrumpir (mientras habla, no escucha)
BARGE_IN_MODE = "speakers"
