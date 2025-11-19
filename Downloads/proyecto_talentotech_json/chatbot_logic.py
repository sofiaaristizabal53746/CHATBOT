import json
import random

# -----------------------------------
# Cargar datos (clima, energía, etc.)
# -----------------------------------
with open("datos.json","r",encoding="utf-8") as f:
    datos=json.load(f)

# -----------------------------------
# Intenciones conversacionales
# -----------------------------------
INTENTS = {
    "saludo": {
        "keywords": ["hola", "buenas", "hey", "qué tal"],
        "responses": [
            "¡Hola! ¿Cómo puedo ayudarte hoy?",
            "¡Buenas! ¿Qué deseas saber?",
            "Hola 😊 ¿en qué puedo apoyarte?"
        ]
    },

    "estado": {
        "keywords": ["cómo estás", "como estas", "que tal"],
        "responses": [
            "Estoy funcionando perfectamente ⚡. ¿Y tú?",
            "Muy bien, gracias por preguntar 😄. ¿En qué te ayudo?",
            "Aquí listo para ayudarte. ¿Qué necesitas?"
        ]
    },

    "capacidad": {
        "keywords": ["qué puedes hacer", "que puedes hacer", "para qué sirves", "funcionas"],
        "responses": [
            "Puedo darte clima, información energética, predicciones solares y datos de ciudades.",
            "Estoy diseñado para ayudarte con datos de clima, energía y consultas generales.",
            "Puedo responder preguntas sobre clima, energía y ciudades. ¡Inténtalo!"
        ]
    },

    "despedida": {
        "keywords": ["adios", "bye", "chao", "hasta luego"],
        "responses": [
            "¡Hasta luego! 👋",
            "Cuídate, aquí estaré si me necesitas.",
            "¡Nos vemos pronto!"
        ]
    },

    "agradecimiento": {
        "keywords": ["gracias", "te lo agradezco"],
        "responses": [
            "¡Con gusto! 😊",
            "Para eso estoy.",
            "¡Siempre es un placer ayudar!"
        ]
    }
}

# -----------------------------------
# Detectar intención del usuario
# -----------------------------------
def detectar_intencion(texto):
    texto = texto.lower()

    for intent, data in INTENTS.items():
        for kw in data["keywords"]:
            if kw in texto:
                return intent

    return None  # No reconoció intención


# -----------------------------------
# Manejo de preguntas reales (clima)
# -----------------------------------
def obtener_clima(ciudad):
    ciudad = ciudad.lower()
    if ciudad in datos:
        temp = datos[ciudad]["temperatura"]
        hum = datos[ciudad]["humedad"]
        return f"El clima en {ciudad.title()} es {temp}°C con una humedad del {hum}%."
    return None


# -----------------------------------
# PROCESAR MENSAJE PRINCIPAL
# -----------------------------------
def procesar_mensaje(mensaje):
    mensaje_l = mensaje.lower()

    # 1. Intentos conversacionales
    intent = detectar_intencion(mensaje_l)
    if intent:
        return random.choice(INTENTS[intent]["responses"])

    # 2. Preguntar por clima
    for ciudad in datos.keys():
        if ciudad in mensaje_l:
            return obtener_clima(ciudad)

    # 3. Comando de ayuda
    if "ayuda" in mensaje_l:
        return "Puedes preguntarme por el clima de una ciudad o pedirme información general 😊"

    # 4. Si no entendió nada
    return random.choice([
        "No estoy seguro de entender eso 🤔. ¿Puedes repetirlo?",
        "Interesante… ¿puedes explicarlo un poco más?",
        "Hmm… no estoy seguro, pero puedo ayudarte con clima o datos energéticos."
    ])
