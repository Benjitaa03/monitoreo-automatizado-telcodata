from datetime import datetime, timezone
import json

def consultar_interfaz(nombre):
    return {
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "dispositivo": "router-lab-01",
        "interfaz": nombre,
        "estado": "up",
        "errores": 0
    }

resultado = consultar_interfaz("GigabitEthernet0/1")

print(json.dumps(resultado, indent=2))
