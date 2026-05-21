# Sistema simples de validação de usuários

def eh_maior_de_idade(idade):
    """Verifica se o usuário é maior de idade."""
    return idade > 18  # BUG: deveria ser >= 18

def calcular_desconto(preco, percentual):
    """Aplica desconto no preço."""
    desconto = preco * (percentual / 100)
    return preco + desconto  # BUG: deveria ser preco - desconto

def saudacao(nome):
    """Retorna uma saudação personalizada."""
    return f"Olá, {nome}! Bem-vindo ao sistema."


if __name__ == "__main__":
    print(eh_maior_de_idade(18))       # Retorna False (errado!)
    print(calcular_desconto(100, 10))  # Retorna 110 (errado!)
    print(saudacao("Maria"))