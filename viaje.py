import requests

API_KEY = "zlDa1qfLn9k4ABZdCFRdCRzUbZ0b6ZA1"

while True:

    origen = input("\nCiudad de Origen (q para salir): ")

    if origen.lower() == "q":
        print("\nPrograma finalizado")
        break

    destino = input("Ciudad de Destino: ")

    url = f"http://www.mapquestapi.com/directions/v2/route?key={API_KEY}&from={origen}&to={destino}"

    datos = requests.get(url).json()

    distancia_millas = datos["route"]["distance"]
    distancia_km = distancia_millas * 1.60934

    tiempo = datos["route"]["formattedTime"]

    combustible_litros = distancia_km / 12

    print("\n========== RESULTADO DEL VIAJE ==========")

    print(f"Ciudad Origen : {origen}")
    print(f"Ciudad Destino: {destino}")

    print(f"\nDistancia: {distancia_km:.2f} KM")

    print(f"Duración del viaje: {tiempo}")

    print(f"Combustible requerido: {combustible_litros:.2f} Litros")

    print("\n========== NARRATIVA DEL VIAJE ==========")

    for paso in datos["route"]["legs"][0]["maneuvers"]:
        print("-", paso["narrative"])

    print("\n=========================================")