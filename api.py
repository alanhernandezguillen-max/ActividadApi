import requests

def obtenerJugadores(users):
    url = f"www.valvesoftware.com/about/stats"
    respuesta = requests.get(url)
    return respuesta.json()