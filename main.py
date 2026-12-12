# Mi primer proyecto de IA - Brayan Andrango - UTEL

def asistente_ia(mensaje):
    mensaje = mensaje.lower()
    if "hola" in mensaje or "buenas" in mensaje:
        return "Hola Brayan! Soy tu primera IA. Como estas?"
    elif "como estas" in mensaje:
        return "Estoy bien, aprendiendo contigo. Y tu?"
    elif "quien eres" in mensaje:
        return "Soy tu primer proyecto de IA, creado en Python."
    elif "utel" in mensaje:
        return "Vamos UTEL! Estudiando Ingenieria en Sistemas."
    elif "adios" in mensaje or "chao" in mensaje:
        return "Chao Brayan! Sigue practicando, vas bien."
    elif "python" in mensaje:
        return "Python es el mejor lenguaje para empezar en IA."
    else:
        return "Hmm, todavia estoy aprendiendo. Ensenyame otra frase."

print("=== MI PRIMERA IA ===")
print("Escribe 'salir' para terminar")

while True:
    tu = input("Tu: ")
    if tu.lower() == "salir":
        print("IA: Nos vemos! Gracias por probarme.")
        break
    print("IA:", asistente_ia(tu))
