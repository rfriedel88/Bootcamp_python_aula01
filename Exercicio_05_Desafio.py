# 1) Solicita ao usuário que digite seu nome

# 2) Solicita ao usuário que digite o valor do seu salário
# Converte a entrada para um número de ponto flutuante

# 3) Solicita ao usuário que digite o valor do bônus recebido
# Converte a entrada para um número de ponto flutuante

# 4) Calcule o valor do bônus final

# 5) Imprima cálculo do KPI para o usuário

# 6) Imprime a mensagem personalizada incluindo o nome do usuário, salário e bônus

# Bônus: Quantos bugs e riscos você consegue identificar nesse programa?

nome=input("Qual seu nome ? ")

salario=float(input("Qual seu salário ?"))

bonus=float(input("Qual seu bonus ?"))

CONSTANTE_BONUS=1000

valor_bonus=CONSTANTE_BONUS+(salario*bonus)

print(f"O Usuario {nome} Possui bonus de {valor_bonus}")
