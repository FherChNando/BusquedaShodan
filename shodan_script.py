import shodan
import sys
from collections import Counter

# Ingresa tus datos aquí
numero_carnet = "1990-21-19088"
nombre_completo = "Oscar Fernando Chalí Tzaj"
curso = "SEGURIDAD Y AUDITORÍA DE SISTEMAS"
seccion = "B"

# Reemplaza 'TU_API_KEY' con tu clave API de Shodan
API_KEY = "0LYubYlDHZq1JIUhaDK9wdx059WwuQC9"

def shodan_search_guatemala(api_key):
    """
    Realiza una búsqueda en Shodan para IPs en Guatemala, 
    filtrando por ciudades específicas y sin usar el filtro 'org'.
    """
    try:
        # Configura el objeto Shodan
        api = shodan.Shodan(api_key)

        # Filtro de búsqueda. 
        # Se pueden añadir más ciudades de Guatemala.
        query = 'country:"GT" port:80'
        print(f"Buscando en Shodan con el filtro: '{query}'...")
        
        # Realiza la búsqueda
        results = api.search(query)

        # Inicializa contadores
        total_ips = results['total']
        puertos_abiertos = []
        
        # Muestra los resultados y recolecta los puertos abiertos
        print("\n--- Resultados de la búsqueda ---")
        for result in results['matches']:
            print("-" * 40)
            print(f"IP: {result['ip_str']}")
            print(f"Puertos abiertos: {result['ports']}")
            print(f"País: {result.get('location', {}).get('country_name', 'N/A')}")
            print(f"Ciudad: {result.get('location', {}).get('city', 'N/A')}")
            
            # Agrega los puertos al listado
            puertos_abiertos.extend(result['ports'])
            
        # Genera el resumen
        print("\n" + "=" * 50)
        print("Resumen de la consulta")
        print("=" * 50)
        print(f"Total de direcciones IP identificadas: {total_ips}")
        
        # Contar la frecuencia de los puertos
        puertos_conteo = Counter(puertos_abiertos)
        
        print("Total de IPs por puerto abierto:")
        for puerto, conteo in puertos_conteo.items():
            print(f"  - Puerto {puerto}: {conteo} IPs")
            
        print("\n" + "=" * 50)
        print("Información del estudiante")
        print("=" * 50)
        print(f"Número de Carnet: {numero_carnet}")
        print(f"Nombre Completo: {nombre_completo}")
        print(f"Curso: {curso}")
        print(f"Sección: {seccion}")
        print("=" * 50)

    except shodan.APIError as e:
        print(f"Error en la API de Shodan: {e}")
    except Exception as e:
        print(f"Ocurrió un error inesperado: {e}")

if __name__ == "__main__":
    if API_KEY == "TU_API_KEY":
        print("Por favor, reemplaza 'TU_API_KEY' en el script con tu clave API de Shodan.")
        sys.exit(1)
    
    shodan_search_guatemala(API_KEY)