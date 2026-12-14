
import pandas as pd
from faker import Faker
import requests
import snowflake.connector
from snowflake.snowpark import Session
import streamlit
import pytest


def test_environment():

    fake = Faker("fr_FR")

    # Génération des données fictives
    data = {
        "client": [fake.name() for _ in range(5)],
        "montant": [120, 250, 80, 450, 90]
    }

    # Création d'un DataFrame
    df = pd.DataFrame(data)

    # Calcul du chiffre d'affaires
    chiffre_affaires = df["montant"].sum()

    # Affichage des résultats
    print(df)
    print("Chiffre d'affaires :", chiffre_affaires)

    # Vérification des résultats
    assert len(df) == 5
    assert chiffre_affaires == 990

    print("Toutes les bibliothèques sont accessibles.")
    print("Test réussi !")


if __name__ == "__main__":
    test_environment()
