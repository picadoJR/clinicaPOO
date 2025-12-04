from paciente import Paciente

class PacienteUrgencias(Paciente):
    RECARGO = 50000  # Valor adicional fijo por atención de urgencias

    def __init__(self, nombre, identificacion, costo_base, prioridad):
        super().__init__(nombre, identificacion, costo_base)
        self._prioridad = prioridad  # Prioridad de 1 (baja) a 5 (alta)

    def calcular_costo(self):
        costo = self._costo_base + self.RECARGO
        if self._prioridad >= 4:
            costo += 20000  # Extra si la prioridad es alta
        costo_total = costo + (costo * self.TASA_ADMIN)
        return costo_total

    def descripcion(self):
        return f"Urgencias - Prioridad {self._prioridad}"
