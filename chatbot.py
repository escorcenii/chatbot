# Chatbot simple en Python

def chatbot_responder(mensaje):
    mensaje = mensaje.lower()
    if "hola" in mensaje:
        return "¡Hola! ¿Cómo estás?"
    elif "adiós" in mensaje or "bye" in mensaje:
        return "Hasta luego, que tengas un buen día."
    elif "cómo estás" in mensaje:
        return "Estoy bien, gracias por preguntar."
    else:
        return "No entiendo lo que dices, pero me interesa aprender más."

# Bucle principal del chatbot
print("Chatbot iniciado. Escribe 'salir' para terminar.")
while True:
    usuario = input("Tú: ")
    if usuario.lower() == "salir":
        print("Chatbot: ¡Adiós!")
        break
    respuesta = chatbot_responder(usuario)
    print("Chatbot:", respuesta)
