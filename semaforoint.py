import random
import time

class Semaforo:
    def __init__(self, nome):
        # Inicializa o cruzamento com tempo padrão e histórico de tráfego
        self.nome = nome
        self.tempo_verde = 30
        self.historico_fluxo = []

    def analisar_fluxo(self):
        # Simula a leitura do sensor de tráfego
        quantidade_veiculos = random.randint(0, 100)

        self.historico_fluxo.append(quantidade_veiculos)

        print(f"{self.nome}: {quantidade_veiculos} veículos detectados.")
        return quantidade_veiculos

    def ajustar_tempo(self, quantidade_veiculos):
        # Ajusta o tempo do sinal conforme a intensidade do fluxo
        if quantidade_veiculos > 70:
            self.tempo_verde = 60
        elif quantidade_veiculos > 50:
            self.tempo_verde = 50
        elif quantidade_veiculos > 30:
            self.tempo_verde = 45
        else:
            self.tempo_verde = 30

        print(f"{self.nome}: Tempo verde ajustado para {self.tempo_verde} segundos.")

    def detectar_emergencia(self):
        # Simula a detecção de veículos prioritários
        emergencia = random.choice([True, False, False, False])

        if emergencia:
            print(f"{self.nome}: VEÍCULO DE EMERGÊNCIA DETECTADO!")
            self.tempo_verde = 90
            print(f"{self.nome}: Prioridade ativada.")

    def verificar_falha(self):
        # Simula falhas eventuais nos sensores
        falha_sensor = random.choice([False, False, False, True])

        if falha_sensor:
            print(f"{self.nome}: ALERTA! Falha detectada no sensor.")

    def mostrar_historico(self):
        # Exibe os dados coletados durante a execução
        print(f"\nHistórico de fluxo do {self.nome}:")

        for fluxo in self.historico_fluxo:
            print(fluxo)


# Coleta informações do operador responsável pelo sistema
nome_operador = input("Digite o nome do operador: ")
idade_operador = int(input("Digite sua idade: "))

print(f"\nOperador: {nome_operador}")
print(f"Idade: {idade_operador}")

# Instancia os cruzamentos monitorados
cruzamento_a = Semaforo("Cruzamento A")
cruzamento_b = Semaforo("Cruzamento B")

# Executa a simulação enquanto o operador desejar continuar
continuar = "s"

while continuar == "s":

    for ciclo in range(5):

        print(f"\n--- CICLO {ciclo + 1} ---")

        # Analisa o tráfego e compartilha os dados entre cruzamentos
        fluxo = cruzamento_a.analisar_fluxo()

        print("Informação enviada para o Cruzamento B.")
        cruzamento_b.ajustar_tempo(fluxo)

        # Executa verificações de emergência e integridade dos sensores
        cruzamento_a.detectar_emergencia()
        cruzamento_b.detectar_emergencia()

        cruzamento_a.verificar_falha()
        cruzamento_b.verificar_falha()

        time.sleep(2)

    # Apresenta o histórico coletado ao final de cada bloco de execução
    cruzamento_a.mostrar_historico()

    continuar = input(
        "\nDeseja executar mais 5 ciclos? (s/n): "
    ).lower()

print("\nSistema encerrado.")
