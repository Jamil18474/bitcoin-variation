import requests


def get_price_change(period):
    # Construction de l'URL pour récupérer les données de prix
    url = f'https://api.binance.com/api/v3/klines?symbol=BTCEUR&interval=1h&limit={period}'
    response = requests.get(url)
    data = response.json()

    # Vérification si des données ont été récupérées
    if not data:
        print("Aucune donnée disponible.")
        return None

    # Extraction des prix d'ouverture et de fermeture
    open_price = float(data[0][1])
    close_price = float(data[-1][4])

    # Calcul de la variation en pourcentage
    variation = ((close_price - open_price) / open_price) * 100
    return variation


def main():
    while True:  # Boucle pour permettre plusieurs entrées
        print("Choisissez une période :")
        print("1. 1 heure")
        print("2. 12 heures")
        print("3. 24 heures")
        print("4. Quitter")

        # Demande à l'utilisateur de faire un choix
        choice = input("Entrez votre choix (1/2/3/4) : ")

        # Détermination de la période en fonction du choix de l'utilisateur
        if choice == '1':
            period = 1
        elif choice == '2':
            period = 12
        elif choice == '3':
            period = 24
        elif choice == '4':
            print("Au revoir!")
            break  # Quitte la boucle et le programme
        else:
            print("Choix invalide. Veuillez réessayer.")
            continue  # Retourne au début de la boucle

        # Appel de la fonction pour obtenir la variation de prix
        variation = get_price_change(period)

        # Affichage de la variation si elle a été calculée
        if variation is not None:
            print(f"La variation du Bitcoin sur {period} heure(s) est de {variation:.2f}%.")
        else:
            print("Erreur lors de la récupération des données.")

    # Pause avant de quitter
    input("Appuyez sur Entrée pour quitter...")


if __name__ == "__main__":
    main()
