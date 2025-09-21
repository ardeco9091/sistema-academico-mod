from sistema import promedio_3, procesar_estudiantes

def test_promedio_3():
    assert promedio_3(10, 8, 6) == 8.0
    assert promedio_3(9.5, 8.25, 10) == 9.25
    assert promedio_3(0, 0, 0) == 0.0

def test_procesar_estudiantes_orden():
    ests = [
        {"nombre":"Ana","apellido":"Garcia","dni":"123","edad":20,"nota1":9,"nota2":8,"nota3":10},
        {"nombre":"Luis","apellido":"Perez","dni":"456","edad":22,"nota1":6,"nota2":7,"nota3":5},
        {"nombre":"Marta","apellido":"Lopez","dni":"789","edad":21,"nota1":10,"nota2":9,"nota3":9}
    ]
    res = procesar_estudiantes(ests)
    assert [r["dni"] for r in res] == ["789", "123", "456"]
    assert res[0]["promedio"] == 9.33
