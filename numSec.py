#Jogo do número secreto
import random

def menu():
    print("Bem-vindo ao Jogo do Número Secreto!")
    print("1. Jogar")
    print("2. Sair")

def sorteia_numero():
    return random.randint(1, 100)

def verifica_chute(chute, numero_secreto, pontos):
    if chute < numero_secreto:
        print("Seu chute é MENOR que o número secreto.")
        return False
    elif chute > numero_secreto:
        print("Seu chute é MAIOR que o número secreto")
        return False
    else:
        print(f'''
        Parabéns, você acertou!🏆
            o número secreto era {numero_secreto} e fez {pontos:.2f} pontos.
                                Obrigado por jogar!!
              ''')
        return True
    
def loss(num_sec):
    print(f'''
                Perdeu brother💀,
                    o número secreto era {num_sec}
                                    Tente novamente!''')

def dificuldade():
    print('''Escolha a dificuldade:
          1. Fácil (10 tentativas)  2. Médio (5 tentativas)  3. Difícil (3 tentativas)''')
    niveis = {1: 10, 2: 5, 3: 3}
    try:
        dif = int(input("Digite o número correspondente à dificuldade: "))
        return niveis.get(dif, 5) # pega o valor de dif, mas se dif não for encontrado, retorna 5 (médio) como padrão
    except ValueError:
        print("Entrada inválida. Definindo dificuldade para Médio (5 tentativas).")
        return 5
    
    
def main():

    while True:
        try:
            menu()
            escolha = int(input("Digite sua escolha: "))
            if escolha == 2:
                print("Até mais!")
                break
            elif escolha != 1:
                raise ValueError("Opção inválida. Por favor, escolha 1 para jogar ou 2 para sair.")
            else:
                num_sec = sorteia_numero()
                tentativas = 0
                max_tentativas = dificuldade()
                pontos = 1000
                while(escolha != 2):
                    try:
                        chute = int(input("Seu chute: "))
                    
                        if verifica_chute(chute, num_sec, pontos):
                            break
                        
                        tentativas+=1
                        pontos =  pontos - float(abs(num_sec - chute))/2
                    
                        if tentativas == max_tentativas:
                            loss(num_sec)
                            break
                    except ValueError:
                        print("Entrada inválida. Por favor, digite um número inteiro para o chute.")
        except ValueError as e:
                print(f"Erro: {e}")
                

if __name__ == '__main__':
    main()