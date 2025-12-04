from paciente import Paciente

class PacienteUCI(Paciente):
    COSTO_DIA = 800000  # Costo por día de hospitalización en UCI

    def __init__(self, nombre, identificacion, costo_base, dias_hosp, soporte_vital):
        super().__init__(nombre, identificacion, costo_base, dias_hosp)
        self._soporte_vital = soporte_vital  # True si tiene soporte vital

    def calcular_costo(self):
        costo = self._costo_base + (self._dias_hosp * self.COSTO_DIA)
        if self._soporte_vital:
            costo += 500000  # Costo adicional por soporte vital
        costo_total = costo + (costo * self.TASA_ADMIN)
        return costo_total

    def descripcion(self):
        soporte = "Con Soporte" if self._soporte_vital else "Sin Soporte"
        return f"UCI - {self._dias_hosp} días, {soporte}"
