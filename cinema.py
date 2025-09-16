print("🎬 Bem-vindo ao sistema de reservas do Cinema no Parque 🎬\n")

# Capacidade da sala
capacidade_total = 100
lugares_ocupados = 0

# Pergunta quantos ingressos a pessoa deseja comprar
quantidade = int(input("Quantos ingressos você deseja comprar? "))

# Verifica se há lugares disponíveis
if quantidade <= (capacidade_total - lugares_ocupados):
    print("Compra realizada com sucesso! ✅")
    lugares_ocupados += quantidade
    print("Agora temos", lugares_ocupados, "lugares ocupados de", capacidade_total)
else:
    print("❌ Não há lugares suficientes disponíveis.")
    print("Lugares livres no momento:", capacidade_total - lugares_ocupados)

print("\nObrigado por utilizar o sistema de reservas!")
