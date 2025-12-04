from paciente import Paciente

class PacienteGeneral(Paciente):
    def __init__(self, nombre, identificacion, costo_base, tipo_consulta, descuento_eps):
        super().__init__(nombre, identificacion, costo_base)
        self._tipo_consulta = tipo_consulta
        self._descuento_eps = descuento_eps  # Ejemplo: 0.10 = 10% descuento EPS

    def calcular_costo(self):
        costo = self._costo_base - (self._costo_base * self._descuento_eps)
        costo_total = costo + (costo * self.TASA_ADMIN)
        return costo_total

    def descripcion(self):
        return f"General - {self._tipo_consulta}"
