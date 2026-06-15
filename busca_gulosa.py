def executar_busca_gulosa(inicio, objetivo, grafo, heuristica):
    # Cada elemento na fronteira: (valor_h, cidade_atual, caminho_ate_aqui)
    fronteira = [(heuristica[inicio], inicio, [inicio])]
    visitados = set()

    print(f"--- Iniciando Busca Gulosa de {inicio} para {objetivo} ---")

    while fronteira:
        # Ordena a fronteira pelo menor valor da heurística h(n)
        fronteira.sort(key=lambda x: x[0])
        
        h_atual, cidade_atual, caminho = fronteira.pop(0)
        print(f"Expandindo: {cidade_atual} (h = {h_atual})")

        if cidade_atual == objetivo:
            return caminho

        if cidade_atual not in visitados:
            visitados.add(cidade_atual)

            for vizinho, _ in grafo.get(cidade_atual, []):
                if vizinho not in visitados:
                    novo_caminho = caminho + [vizinho]
                    fronteira.append((heuristica[vizinho], vizinho, novo_caminho))

    return None
