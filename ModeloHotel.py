# Estudo feito para treinar a linguagem Python,
# criando um esquema de reservas de um hotel.

print("SISTEMA DE RESERVAS - HOTEL")

diarias = int(input("Quantidade de diárias:"))
hospedes = int(input("Quantidade de hospedes:"))

print("\n1 - Standart - R$ 150")
print("2 - Luxo - R$ 250")
print("3 - Suíte - R$ 400")

tipo = int(input("Escolha o tipo de quarto que deseja:"))

if tipo == 1:
    quarto = "Standart"
    valorDiaria = 150
elif tipo == 2:
    quarto = "Luxo"
    valorDiaria = 250
elif tipo == 3:
    quarto = "Suite"
    valorDiaria = 400
else:
    print("Tipo de quarto inválido.")
    exit()
    
valorTotal = valorDiaria * diarias

if diarias > 5:
    desconto = valorTotal * 0.10
else:
    desconto = 0
    
if hospedes > 4:
    taxa = 50 * diarias
    valorTotal + valorTotal + taxa
else:
    taxa = 0
    
print("\nResumo da Reserva:")
print(f"Quarto:  {quarto}")
print(f"Diárias:  {diarias}")
print(f"Hospedes:  {hospedes}")
print(f"Descontos:  {desconto: .2f}")
print(f"Taxa R$:  {taxa: .2f}")
print(f"Valor Total:  {valorTotal}")









