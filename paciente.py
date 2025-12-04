from abc import ABC, abstractmethod

class Paciente(ABC):
    TASA_ADMIN = 0.05  # 5% de recargo administrativo

    def __init__(self, nombre, identificacion, costo_base, dias_hosp=0):
        self._nombre = nombre
        self._identificacion = identificacion
        self._costo_base = costo_base
        self._dias_hosp = dias_hosp

    @abstractmethod
    def calcular_costo(self):
        """Método obligatorio: calcular el costo total del paciente."""
        pass

    @abstractmethod
    def descripcion(self):
        """Método obligatorio: devolver una descripción del paciente."""
        pass
