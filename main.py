from cliente import Cliente
from mesa import Mesa
from restaurante import Restaurante

def main():
    restaurante = Restaurante()

    mesa1 = restaurante.adicionar_mesa(1, 5)
    cliente1 = restaurante.adicionar_cliente("Carlos", "21980878846")

    # Criando reservas fora de ordem
    restaurante.criar_reserva(cliente1, mesa1, "20/12/2026", "20:00", 2)
    restaurante.criar_reserva(cliente1, mesa1, "20/12/2026", "12:00", 3)
    restaurante.criar_reserva(cliente1, mesa1, "20/12/2026", "16:00", 2)

    # Consultando reservas do dia
    reservas = restaurante.reserva_do_dia("20/12/2026")

    print("\nRESERVAS DO DIA")
    print("=" * 30)

    for reserva in reservas:
        reserva.mostrar_reserva()
        print("-" * 30)

if __name__ == "__main__":
    main()