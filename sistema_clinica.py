from paciente import Paciente

class SistemaClinica:
    def __init__(self):
        self.pacientes = []

    def agregar_paciente(self, paciente):
        self.pacientes.append(paciente)

    def generar_reporte(self):
        total_general = 0
        total_admin = 0

        print("\n=== REPORTE DE FACTURACIÓN CLÍNICA ===")
        for i, p in enumerate(self.pacientes, start=1):
            costo = p.calcular_costo()
            admin = costo * Paciente.TASA_ADMIN
            total_general += costo
            total_admin += admin
            print(f"{i}. Paciente: {p._nombre} ({p.descripcion()}) -> Costo Final: ${costo:,.0f}")

        print("-" * 56)
        print(f"TOTAL FACTURACIÓN CLÍNICA: ${total_general:,.0f}")
        print(f"TOTAL INGRESOS por Tasa Administrativa (5%): ${total_admin:,.0f}")
        