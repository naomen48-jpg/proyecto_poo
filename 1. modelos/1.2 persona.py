class Persona:
    # Clase base
    def __init__(self, nombre, edad):
        self.__nombre = nombre   # atributo privado (encapsulación)
        self.__edad = edad

    def get_nombre(self):
        return self.__nombre

    def get_edad(self):
        return self.__edad

    def describir(self):
        return f"Persona: {self.__nombre}, Edad: {self.__edad}"
