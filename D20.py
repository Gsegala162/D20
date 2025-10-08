import random

def rolar_D20():
    """
    rola um dado de 20 lados e retorna o resultado.
    """
    return random.randint(1, 20)

def mensagem_personalizada(resultado):
    """
    exibe uma mensagem personalizada com base no resultado da rolagem.
    """
    if resultado == 20:
        print(f"Você rolou: 20,certo critico!")
    
    elif resultado == 1:
        print(f"você rolou: 1, falha critica...")

    elif resultado == 10:
        print(f"você rolou: 10, acerto médio.")

    else:
        print(f"você rolou: {resultado} ")

#executa uma unica rolagem com mensagem
resultado = rolar_D20()
mensagem_personalizada(resultado)