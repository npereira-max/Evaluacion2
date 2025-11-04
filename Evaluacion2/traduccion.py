import requests
import urllib.parse

route_url = "https://graphhopper.com/api/1/route?"
key = "80a3e251-d42c-44aa-a89f-d4ff13692f8b"

def geocoding(location, key):
    geocode_url = "https://graphhopper.com/api/1/geocode?"
    url = geocode_url + urllib.parse.urlencode({"q": location, "limit": "1", "key": key})
    replydata = requests.get(url)
    json_data = replydata.json()

    if replydata.status_code == 200 and len(json_data["hits"]) != 0:
        lat = json_data["hits"][0]["point"]["lat"]
        lng = json_data["hits"][0]["point"]["lng"]
        name = json_data["hits"][0]["name"]
        print(f"Ubicación encontrada: {name} ({lat:.2f}, {lng:.2f})")
        return lat, lng
    else:
        print("❌ No se encontró la ubicación. Intente nuevamente.")
        return None, None

while True:
    print("\n=========================================")
    print("🌎 Calculadora de rutas con GraphHopper")
    print("=========================================")
    print("Tipos de vehículo disponibles: auto, bicicleta, a pie")
    vehicle_input = input("Ingrese el tipo de vehículo o 's' para salir: ")

    if vehicle_input.lower() in ["s", "salir"]:
        print("Saliendo del programa...")
        break

    
    if vehicle_input.lower() in ["auto", "coche"]:
        vehicle = "car"
    elif vehicle_input.lower() in ["bicicleta", "bici"]:
        vehicle = "bike"
    elif vehicle_input.lower() in ["a pie", "caminar", "peatonal"]:
        vehicle = "foot"
    else:
        print("Tipo de vehículo no reconocido. Se usará 'auto' por defecto.")
        vehicle = "car"

    origen = input("Ingrese el punto de origen (o 's' para salir): ")
    if origen.lower() in ["s", "salir"]:
        break

    destino = input("Ingrese el punto de destino (o 's' para salir): ")
    if destino.lower() in ["s", "salir"]:
        break

    lat1, lon1 = geocoding(origen, key)
    lat2, lon2 = geocoding(destino, key)

    if lat1 and lat2:
        route = requests.get(f"{route_url}point={lat1},{lon1}&point={lat2},{lon2}&vehicle={vehicle}&locale=es&key={key}")
        data = route.json()

        if "paths" in data:
            distancia = data["paths"][0]["distance"] / 1000
            tiempo = data["paths"][0]["time"] / 60000
            print(f"\n📏 Distancia total: {distancia:.2f} km")
            print(f"⏱️  Tiempo estimado: {tiempo:.2f} minutos")

            print("\n🗺️  Instrucciones paso a paso:")
            for i, step in enumerate(data["paths"][0]["instructions"]):
                print(f"Paso {i+1}: {step['text']}")
        else:
            print("❌ No se pudo calcular la ruta. Verifique los datos ingresados.")
    else:
        print("Error: No se pudo obtener coordenadas del origen o destino.")
