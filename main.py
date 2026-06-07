import json
import sys

# Dicionário de aeronaves: (Velocidade km/h, Consumo litros/hora)
AERONAVES = {
    "1": {"nome": "Turboélice Regional (ATR-72)", "velocidade": 500.0, "consumo": 800.0},
    "2": {"nome": "Jato Comercial (Boeing 737)", "velocidade": 850.0, "consumo": 3600.0},
    "3": {"nome": "Jato Executivo Rápido (Gulfstream G650)", "velocidade": 950.0, "consumo": 1900.0}
}

def carregar_dados(caminho_json="distances.json"):
    try:
        with open(caminho_json, "r", encoding="utf-8") as f:
            return json.load(f)
    except FileNotFoundError:
        print(f"Erro: O arquivo '{caminho_json}' não foi encontrado.")
        sys.exit(1)
    except json.JSONDecodeError:
        print("Erro: O arquivo JSON está malformado.")
        sys.exit(1)

def formatar_tempo(horas_decimais):
    horas = int(horas_decimais)
    minutos = round((horas_decimais - horas) * 60)
    return f"{horas}h {minutos}min"

def obter_escolha(lista_opcoes, mensagem_prompt):
    while True:
        try:
            escolha = int(input(mensagem_prompt)) - 1
            if 0 <= escolha < len(lista_opcoes):
                return lista_opcoes[escolha]
            print("Opção fora dos limites. Tente novamente.")
        except ValueError:
            print("Entrada inválida. Digite um número.")

def main():
    dados = carregar_dados()
    origens = dados.get("origens", {})
    lista_origens = list(origens.keys())

    print("=== SIMULADOR DE FLUXO DE VOO v2.0 ===")

    while True:
        print("\n--- NOVA SIMULAÇÃO ---")
        print("Cidades de Origem disponíveis:")
        for i, cidade in enumerate(lista_origens, 1):
            print(f"[{i}] {cidade}")
        print("[0] Sair do Simulador")

        token_origem = input("\nEscolha a cidade de Origem (ou 0 para sair): ").strip()
        if token_origem == "0":
            print("\nSimulador encerrado. Bons voos!")
            break
        
        try:
            opc = int(token_origem) - 1
            if not (0 <= opc < len(lista_origens)):
                print("Opção inválida.")
                continue
            cidade_origem = lista_origens[opc]
        except ValueError:
            print("Entrada inválida.")
            continue

        destinos = origens[cidade_origem]
        lista_destinos = list(destinos.keys())

        print(f"\nDestinos disponíveis saindo de {cidade_origem}:")
        for i, cidade in enumerate(lista_destinos, 1):
            print(f"[{i}] {cidade}")
        
        cidade_destino = obter_escolha(lista_destinos, "\nEscolha o número da cidade de Destino: ")
        distancia = destinos[cidade_destino]

        print("\nAeronaves disponíveis para a rota:")
        for k, v in AERONAVES.items():
            print(f"[{k}] {v['nome']} - Cruzeiro: {int(v['velocidade'])} km/h")
        
        while True:
            id_aeronave = input("\nEscolha a aeronave: ").strip()
            if id_aeronave in AERONAVES:
                break
            print("Aeronave inválida. Escolha de 1 a 3.")

        aeronave = AERONAVES[id_aeronave]
        
        # Cálculos de Engenharia de Voo
        tempo_estimado = distancia / aeronave["velocidade"]
        combustivel_estimado = tempo_estimado * aeronave["consumo"]
        
        tempo_formatado = formatar_tempo(tempo_estimado)

        print("\n" + "="*50)
        print(f"ROTA: {cidade_origem} ✈ {cidade_destino}")
        print(f"AERONAVE: {aeronave['nome']}")
        print(f"DISTÂNCIA AÉREA: {distancia} km")
        print(f"TEMPO ESTIMADO DE VOO: {tempo_formatado}")
        print(f"CONSUMO ESTIMADO DE QAV: {combustivel_estimado:.1f} Litros")
        print("="*50)

        input("\nPressione Enter para continuar...")

if __name__ == "__main__":
    main()