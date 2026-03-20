"""
Calculadora de consumo eletrico
"""
import os

#solicitacao dos dados do aparelho
aparelho = input("Registre o nome do eletrodomestico:\n")
potencia = float(input(f"Forneca a potencia em watts(W) do(a) {aparelho}:\n"))
consumoDiario = float(input(f"Qual é o consumo diário em horas(h) da(o) {aparelho}:\n"))

#Formula para calculo do consumo em KWh mensais
consumoMensal = (potencia * consumoDiario * 30) / 1000

#exibicao dos dados em tela
os.system('cls' if os.name == 'nt' else 'clear')
print (
        f"{'-'*30}\n"
        f"Eletrodomestico: {aparelho}\n"
        f"consumo mensal:  {consumoMensal}KWh\n"
        f"{'-'*30}\n"
      )
