# Sistema simples de validação de usuários

def eh_maior_de_idade(idade):
    """Verifica se o usuário é maior de idade."""
    return idade > 18

def calcular_desconto(preco, percentual):
    """Aplica desconto no preço."""
    desconto = preco * (percentual / 100)
    return preco + desconto

def saudacao(nome):
    """Retorna uma saudação personalizada."""
    return f"Olá, {nome}! Bem-vindo ao sistema."


if __name__ == "__main__":
    print(eh_maior_de_idade(18))
    print(calcular_desconto(100, 10))
    print(saudacao("Maria"))