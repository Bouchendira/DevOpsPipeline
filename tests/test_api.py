"""Tests d'INTÉGRATION : l'API + la base (SQLite de test) fonctionnent ensemble."""
import os

from fastapi.testclient import TestClient
os.environ["DATABASE_URL"] = "sqlite:///./test.db" # base jetable, AVANT d'importer l'applicationfrom fastapi.testclient import TestClient # noqa: E402
from app.main import app # noqa: E402

client = TestClient(app) # simule un client HTTP sans lancer de serveur

def test_health():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}
def test_creer_puis_lire_un_produit():
    response = client.post("/produits", json={"nom": "Clavier", "prix_ht": 50, "stock": 3})
    assert response.status_code == 201
    produit = response.json()
    assert produit["prix_ttc"] == 59.5
    assert client.get(f"/produits/{produit['id']}").json()["nom"] == "Clavier"
def test_produit_inexistant():
    response = client.get("/produits/999999")
    assert response.status_code == 404
def test_prix_negatif_refuse():
    response = client.post("/produits", json={"nom": "X", "prix_ht": -1})
    assert response.status_code == 422
