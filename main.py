from cliente import Cliente
from mesa import Mesa
from restaurante import Restaurante

def main():
    restaurante = Restaurante()

    restaurante.adicionar_cliente("Carlos", "21980878846")
    restaurante.adicionar_cliente("João", "21999999999")
    restaurante.adicionar_cliente("Maria", "21988888888")

    # Busca de cliente existente
    cliente = restaurante.buscar_cliente("21999999999")

    if cliente:
        print("Cliente encontrado!")
        cliente.mostrar_cliente()
    else:
        print("Cliente não encontrado.")

    print("-" * 30)

    # Busca de cliente inexistente
    cliente = restaurante.buscar_cliente("21000000000")

    if cliente:
        print("Cliente encontrado!")
        cliente.mostrar_cliente()
    else:
        print("Cliente não encontrado.")

if __name__ == "__main__":
    main()