from paciente_general import PacienteGeneral
from paciente_urgencias import PacienteUrgencias
from paciente_uci import PacienteUCI
from sistema_clinica import SistemaClinica

def main():
    sistema = SistemaClinica()

    while True:
        print("\n=== MENÚ CLÍNICA ===")
        print("1. Paciente General\n2. Urgencias\n3. UCI\n4. Ver reporte\n5. Salir")
        opcion = input("Opción: ")

        if opcion == "1":
            try:
                p = PacienteGeneral(
                    input("Nombre: "),
                    float(input("ID: ")),
                    float(input("Costo base: ")),
                    input("Tipo de consulta: "),
                    float(input("Descuento EPS (ej: 0.05): "))
                )
                sistema.agregar_paciente(p)
            except ValueError:
                print("❌ Ingresa valores numéricos válidos.")

        elif opcion == "2":
            try:
                p = PacienteUrgencias(
                    input("Nombre: "),
                    input("ID: "),
                    float(input("Costo base: ")),
                    int(input("Prioridad (1-5): "))
                )
                sistema.agregar_paciente(p)
            except ValueError:
                print("❌ Datos inválidos.")

        elif opcion == "3":
            try:
                p = PacienteUCI(
                    input("Nombre: "),
                    input("ID: "),
                    float(input("Costo base: ")),
                    int(input("Días de hospitalización: ")),
                    input("¿Soporte vital? (s/n): ").lower() == "s"
                )
                sistema.agregar_paciente(p)
            except ValueError:
                print("❌ Datos inválidos.")

        elif opcion == "4":
            sistema.generar_reporte()

        elif opcion == "5":
            print("👋 Saliendo del sistema...")
            break

        else:
            print("⚠️ Opción no válida.")


if __name__ == "__main__":
    main()
