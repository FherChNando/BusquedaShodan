import requests
from collections import Counter
import sys

# Ingresa tus datos aquí
numero_carnet = "1990-21-19088"
nombre_completo = "Oscar Fenando Chalí Tzaj"
curso = "Auditoria de sistemas"
seccion = "B"

# Reemplaza 'TU_ZOOMEYE_API_KEY' con tu clave API de ZoomEye
API_KEY = "364A2605-648c-9d722-f2f9-07f22f66185"

def zoomeye_search_guatemala(api_key):
    """
    Realiza una búsqueda en ZoomEye para IPs en Guatemala con un filtro de puerto.
    """
    try:
        # URL de la API de ZoomEye
        api_url = "https://api.zoomeye.org/host/search"
        
        # Filtro de búsqueda más específico
        # Agregamos el puerto 80 para reducir la cantidad de resultados
        query = 'city:"Jalapa" port:80'
        
        # Cabecera de la solicitud con la clave API
        headers = {
            'API-KEY': api_key
        }
        
        # Parámetros de la consulta
        params = {
            'query': query
        }

        print(f"Buscando en ZoomEye con el filtro: '{query}'...")
        
        # Realiza la solicitud a la API
        response = requests.get(api_url, headers=headers, params=params)
        response.raise_for_status()  # Lanza una excepción para errores HTTP
        
        results = response.json()

        # ... (el resto del código sigue siendo el mismo) ...

    except requests.exceptions.HTTPError as e:
        print(f"Error en la API de ZoomEye: {e}")
    except Exception as e:
        print(f"Ocurrió un error inesperado: {e}")

if __name__ == "__main__":
    if API_KEY == "TU_ZOOMEYE_API_KEY":
        print("Por favor, reemplaza 'TU_ZOOMEYE_API_KEY' en el script con tu clave API de ZoomEye.")
        sys.exit(1)
    
    zoomeye_search_guatemala(API_KEY)