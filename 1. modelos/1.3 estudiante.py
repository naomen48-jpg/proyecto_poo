from modelos.persona import Persona

class Estudiante(Persona):  # herencia
    def __init__(self, nombre, edad, carrera):
        super().__init__(nombre, edad)
        self.carrera = carrera

    def describir(self):  # polimorfismo
        return f"Estudiante: {self.get_nombre()}, Edad: {self.get_edad()}, Carrera: {self.carrera}"
