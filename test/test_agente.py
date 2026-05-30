
import sys
import os

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from agente.agent import explicar_concepto

def test_conceptos():
    print("=== PRUEBAS DEL AGENTE ===\n")
    
    pruebas = ["api", "API", "algoritmo", "base de datos", "machine learning"]
    
    for prueba in pruebas:
        resultado = explicar_concepto(prueba)
        print(f"Pregunta: {prueba}")
        print(f"Respuesta: {resultado['respuesta']}")
        print(f"Estado: {resultado['status']}\n")

if __name__ == "__main__":
    test_conceptos()
