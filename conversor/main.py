import cotacao
import time
import os

def limpar_tela():
    os.system("cls" if os.name == "nt" else "clear")

print("========================\n")
print("Projeto conversor de moeda")
print("Dev: Levy Souza Matias\n")
print("========================")

time.sleep(5)
limpar_tela()

real = float(input("Informe o valor em reais: "))

while True:
    limpar_tela()

    print("========================\n")
    print("Conversor de moedas\n")
    print("1 - Converter moedas")
    print("2 - Finalizar o programa\n")
    print("========================\n")

    escolha = int(input(": "))
    limpar_tela()
    
    match escolha:
        case 1:
            limpar_tela()
            print("Escolha uma das moedas listadas abaixo")
            print("1 - Dólar")
            print("2 - Euro")
            print("3 - Iene")
            print("0 - Voltar ao menu")

            resposta = int(input(": "))

            match resposta:
                case 1:
                    dolar = cotacao.pegar_cotacao("USDBRL=X")
                    if dolar:
                        resultado = real / dolar
                        print(f"A cotação atual do dólar está: R$ {dolar:.2f}")
                        print(f"Seu valor em reais convertido para dólar é: {resultado:.2f}")
                    else:
                        print("Erro ao obter cotação do dólar")

                    time.sleep(5)

                case 2:
                    euro = cotacao.pegar_cotacao("EURBRL=X")
                    if euro:
                        resultado = real / euro
                        print(f"A cotação atual do euro está: R$ {euro:.2f}")
                        print(f"Seu valor em reais convertido para euro é: {resultado:.2f}")
                    else:
                        print("Erro ao obter cotação do euro")

                    time.sleep(5)

                case 3:
                    iene = cotacao.pegar_cotacao("JPYBRL=X")
                    if iene:
                        resultado = real / iene
                        print(f"A cotação atual do Iene está: R$ {iene:.2f}")
                        print(f"Seu valor em reais convertido para Iene é: {resultado:.2f}")

                    time.sleep(5)

                case 0:
                    continue 

                case _:
                    print("Opção inválida")
                    time.sleep(2)

        case 2:
            print("Programa finalizado com sucesso")
            time.sleep(2)
            break 

        case _:
            print("Opção inválida")
            time.sleep(2)
