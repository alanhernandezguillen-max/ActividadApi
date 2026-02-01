import requests

# Function to get online player stats from Steam API
def obtenerJugadores():
    url = 'https://www.valvesoftware.com/about/stats'
    response = requests.get(url)
    if response.status_code == 200:
        return response.json()
    else:
        return None

# Function to extract user data
def extraerUsers(datos_json):
    if datos_json:
        return {
            'usuarios_online': datos_json.get('users_online'),
            'usuarios_ingame': datos_json.get('users_ingame')
        }
    return None

def procesarJugadores():
    datos_json = obtenerJugadores()
    usuarios_online = extraerUsers(datos_json)

    
    return usuarios_online

