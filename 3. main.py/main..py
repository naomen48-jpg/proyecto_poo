from modelos.persona import Persona
from modelos.estudiante import Estudiante
from servicios.gestion_personas import mostrar_descripcion

def main():
    persona1 = Persona("Carlos", 40)
    estudiante1 = Estudiante("Ana", 20, "Ingeniería")

    mostrar_descripcion(persona1)
    mostrar_descripcion(estudiante1)

if __name__ == "__main__":
    main()
