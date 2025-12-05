"""
===========================================================
        ADAPTER: Integración de APIs (SOAP, REST, Graph)
              Ejemplo práctico en Videojuegos
===========================================================

Contexto:
Un juego necesita obtener información de un perfil de jugador
(vida, nivel, monedas) usando una única interfaz. Sin embargo,
el backend ofrece diferentes tipos de APIs: REST, SOAP y Graph.

El Adapter permite envolver cada cliente específico para ofrecer
una interfaz común `PlayerAPI` con el método `get_player(player_id)`.

Beneficios:
 - El motor del juego solo usa PlayerAPI sin importar el origen.
 - Facilita integración con servicios de terceros.
 - Evita duplicar lógica de parseo en el motor.

"""

import json
import xml.etree.ElementTree as ET
from typing import Dict


# ============================================================
# Interfaz común esperada por el juego
# ============================================================

class PlayerAPI:
    """Interfaz estándar para obtener datos de jugador."""

    def get_player(self, player_id: str) -> Dict:
        raise NotImplementedError


# ============================================================
# Clientes específicos (simulados)
# ============================================================

class RestClient:
    """Simula un cliente REST que devuelve JSON."""

    def fetch_player(self, player_id: str) -> str:
        # Simula una respuesta JSON en string
        response = {
            "id": player_id,
            "level": 10,
            "hp": 80,
            "coins": 250
        }
        return json.dumps(response)


class SoapClient:
    """Simula un cliente SOAP que devuelve XML."""

    def call_getPlayer(self, player_id: str) -> str:
        # Simula respuesta SOAP (XML)
        # Nota: en la vida real habría envoltura SOAP; aquí se simplifica
        xml = f"""
        <Player>
            <Id>{player_id}</Id>
            <Level>7</Level>
            <HP>60</HP>
            <Coins>120</Coins>
        </Player>
        """
        return xml.strip()


class GraphClient:
    """Simula un cliente GraphQL que devuelve un dict anidado."""

    def query_player(self, player_id: str) -> Dict:
        # Simula respuesta anidada típica de Graph APIs
        return {
            "data": {
                "player": {
                    "id": player_id,
                    "attributes": {
                        "level": 15,
                        "hp": 95,
                        "coins": 999
                    }
                }
            }
        }


# ============================================================
# Adapters que convierten cada cliente a PlayerAPI
# ============================================================

class RestAdapter(PlayerAPI):
    def __init__(self, client: RestClient):
        self.client = client

    def get_player(self, player_id: str) -> Dict:
        raw = self.client.fetch_player(player_id)
        data = json.loads(raw)
        return {
            "id": data.get("id"),
            "level": data.get("level"),
            "hp": data.get("hp"),
            "coins": data.get("coins"),
        }


class SoapAdapter(PlayerAPI):
    def __init__(self, client: SoapClient):
        self.client = client

    def get_player(self, player_id: str) -> Dict:
        raw = self.client.call_getPlayer(player_id)
        # Parse XML simple
        root = ET.fromstring(raw)
        return {
            "id": root.findtext("Id"),
            "level": int(root.findtext("Level")),
            "hp": int(root.findtext("HP")),
            "coins": int(root.findtext("Coins")),
        }


class GraphAdapter(PlayerAPI):
    def __init__(self, client: GraphClient):
        self.client = client

    def get_player(self, player_id: str) -> Dict:
        raw = self.client.query_player(player_id)
        player = raw.get("data", {}).get("player", {})
        attrs = player.get("attributes", {})
        return {
            "id": player.get("id"),
            "level": attrs.get("level"),
            "hp": attrs.get("hp"),
            "coins": attrs.get("coins"),
        }


# ============================================================
# Motor del juego que usa PlayerAPI
# ============================================================

class GameEngine:
    def __init__(self, player_api: PlayerAPI):
        self.player_api = player_api

    def show_player(self, player_id: str):
        player = self.player_api.get_player(player_id)
        print("--- Datos del jugador ---")
        print(f"ID: {player.get('id')}")
        print(f"Nivel: {player.get('level')}")
        print(f"HP: {player.get('hp')}")
        print(f"Monedas: {player.get('coins')}")


# ============================================================
# Demostración práctica
# ============================================================

def ejemplo():
    print("=== Adapter: Integración REST, SOAP y Graph (simulado) ===")

    rest = RestClient()
    soap = SoapClient()
    graph = GraphClient()

    adapters = [RestAdapter(rest), SoapAdapter(soap), GraphAdapter(graph)]

    for adapter in adapters:
        engine = GameEngine(adapter)
        engine.show_player("player-123")
        print()


if __name__ == "__main__":
    print("============================================")
    print(" Ejecutando ejemplo: Adapter (APIs variadas)")
    print("============================================")
    ejemplo()
