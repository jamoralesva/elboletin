import hashlib
from datetime import datetime
from dataclasses import dataclass, field

@dataclass
class Reporte:
    user_hash: str
    lugar: str
    producto: str
    precio: float
    calidad: int
    fecha: str = field(default_factory=lambda: datetime.now().isoformat())

# Repositorios globales para la demo
raw_reports = [
    Reporte(hashlib.sha256(b"user1").hexdigest(), "Chapinero", "Papa Sabanera", 3200.0, 4),
    Reporte(hashlib.sha256(b"user2").hexdigest(), "Teusaquillo", "Huevos AA", 16500.0, 5)
]

user_wallets = {
    # user_hash: {"tokens": 50, "reputation": 1.0}
}