# Bitcoin Variation Tracker

## Description

Application Python en ligne de commande pour suivre les variations du prix du Bitcoin (BTC/EUR) en temps réel via l'API Binance.

## Fonctionnalités

- Suivi des variations Bitcoin sur différentes périodes (1h, 12h, 24h)
- Interface utilisateur interactive en ligne de commande
- Récupération de données en temps réel via l'API Binance
- Calcul automatique des pourcentages de variation
- Gestion d'erreurs pour les problèmes de connexion

## Prérequis

- Python

## Installation

1. Cloner le repository

```bash
git clone https://github.com/Jamil18474/bitcoin-variation.git
cd bitcoin-variation
```

2. Installer les dépendances

```bash
pip install requests
```

## Utilisation

1. Lancer l'application :

```bash
python bitcoin_variation.py
```

2. Choisir une période d'analyse :
        1 : Variation sur 1 heure
        2 : Variation sur 12 heures
        3 : Variation sur 24 heures
        4 : Quitter

3. Consulter le résultat affiché


## API utilisée

Binance Klines API : https://api.binance.com/api/v3/klines
Paire de trading : BTC/EUR

