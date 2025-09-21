from typing import Dict, Any, List

def promedio_3(n1: float, n2: float, n3: float) -> float:
    return round((float(n1) + float(n2) + float(n3)) / 3.0, 2)

def procesar_estudiantes(estudiantes: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
    salida = []
    for e in estudiantes:
        n1 = e.get("nota1", 0)
        n2 = e.get("nota2", 0)
        n3 = e.get("nota3", 0)
        prom = promedio_3(n1, n2, n3)
        salida.append({
            "nombre": e.get("nombre", ""),
            "apellido": e.get("apellido", ""),
            "dni": e.get("dni", ""),
            "edad": e.get("edad", 0),
            "promedio": prom
        })
    salida.sort(key=lambda x: x["promedio"], reverse=True)
    return salida
