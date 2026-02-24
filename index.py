import random
import time

def limpa_tela():
    print('\n' * 50)
    
def exibir():
    dificuldade = 'Fácil'
    tentativas = 10
    b = 50
   
    while True:
        
        print(f'{dificuldade} - {tentativas} tentativas - Número até {b}')
        muda = input('Quer mudar de dificuldade? Digite sim ou não: ')
        
        if muda == 'sim':
            escolher = input('Escolha de 1 a 3 a dificuldade:\n1 - Médio\n2 - Hard\n3 - Impossível\n')
         
            if escolher == '1':
                return 'Médio', 7, 100
            
            elif escolher == '2':
                return 'Hard', 5, 200
            
            elif escolher == '3':
                return 'Impossível', 3, 500
                
        elif muda == 'não':
            return dificuldade, tentativas, b

def jogo(dificuldade, tentativas, b):
    
    acertou = False
    numero_secreto = random.randint(1, b)
    
    while not acertou:
        
        if tentativas == 0:
            print(f'O número secreto era {numero_secreto}')
            break
        
        chute = int(input(f'Tentativa {tentativas} restantes. Seu chute: '))
        
        if chute == numero_secreto:
            print('Acertou!')
            acertou = True
        
        elif chute > numero_secreto:
            print('O número é menor!')
            tentativas -= 1
        
        else:
            print('O número é maior!')
            tentativas -= 1




dificuldade, tentativas, b = exibir()
jogo(dificuldade, tentativas, b)
