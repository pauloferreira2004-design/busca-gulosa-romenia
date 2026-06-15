from dados import mapa_romenia, heuristica_bucareste
from busca_gulosa import executar_busca_gulosa

def main():
    origem = 'Arad'
    destino = 'Bucharest'
    
    caminho_final = executar_busca_gulosa(origem, destino, mapa_romenia, heuristica_bucareste)

    print("\n--- Resultado ---")
    if caminho_final:
        print("Caminho encontrado:", " -> ".join(caminho_final))
    else:
        print("Não foi possível encontrar um caminho.")

if __name__ == "__main__":
    main()
