# .src/gerenciamento/gerenciador_estudo.py

from collections import deque
# Os imports abaixo dependem da estrutura de pastas do seu projeto.
# Supondo que você tenha:
# /seu_projeto
#   /src
#     /nucleo
#       materia.py
#       topico.py
#     /gerenciamento
#       gerenciador_estudo.py
#   /scripts
#     app_streamlit.py
#
# from src.nucleo.materia import Materia
# from src.nucleo.topico import Topico

class GerenciadorEstudo:
    """Gerencia as matérias, tópicos e a lógica de estudo."""

    def __init__(self):
        # Usando dicionários (Tabelas Hash) para acesso rápido
        self._materias = {}
        self._grafo_estudo = {}

    def adicionar_materia(self, materia): # Removido type hint para rodar sem os imports
        """Adiciona uma nova matéria ao gerenciador."""
        self._materias[materia.nome] = materia
        self.construir_grafo_para_materia(materia)

    def construir_grafo_para_materia(self, materia): # Removido type hint
        """Constrói a representação de grafo para os tópicos de uma matéria."""
        # Implementando um grafo com Tabela Hash (dicionário)
        # Assume que a classe Materia tem um atributo _topicos (dicionário)
        self._grafo_estudo[materia.nome] = {topico.nome: topico.pre_requisitos for topico in materia._topicos.values()}

    def obter_plano_de_estudo(self, nome_materia: str, topico_final: str):
        """
        Gera uma ordem de estudo sugerida usando Pesquisa em Largura (BFS).
        Este método encontra o caminho de pré-requisitos até o tópico final.
        """
        if nome_materia not in self._grafo_estudo:
            return ["Matéria não encontrada."]

        grafo = self._grafo_estudo[nome_materia]
        if topico_final not in grafo:
            return ["Tópico final não encontrado."]

        # Fila para a Pesquisa em Largura (BFS)
        fila = deque()
        ordem_estudo = []
        verificados = set()

        # Começamos pelo tópico final e buscamos seus pré-requisitos
        fila.append(topico_final)
        verificados.add(topico_final)
        
        while fila:
            topico_atual = fila.popleft() # Desenfileirar
            ordem_estudo.insert(0, topico_atual) # Insere no início para manter a ordem

            # Adiciona os pré-requisitos do tópico atual na fila
            for pre_req in grafo.get(topico_atual, []):
                if pre_req not in verificados:
                    fila.append(pre_req) # Enfileirar
                    verificados.add(pre_req)
        
        return ordem_estudo
    
    # Demonstração de Recursão
    def contar_topicos_recursivamente(self, nome_materia: str):
        """
        Conta o total de tópicos em uma matéria de forma recursiva.
        """
        materia = self._materias.get(nome_materia)
        if not materia:
            return 0
        
        topicos_lista = list(materia._topicos.values())
        return self._contar_recursivo(topicos_lista)

    def _contar_recursivo(self, topicos: list):
        # Caso base: a lista de tópicos está vazia
        if not topicos:
            return 0
        # Caso recursivo: conta 1 + o resto da lista
        return 1 + self._contar_recursivo(topicos[1:])

    # Demonstração de Algoritmos de Busca
    def busca_binaria_topico(self, nome_materia: str, nome_topico: str):
        """
        Busca um tópico em uma matéria usando pesquisa binária.
        Requer que a lista de tópicos esteja ordenada.
        """
        materia = self._materias.get(nome_materia)
        if not materia:
            return "Matéria não encontrada."

        # A pesquisa binária só funciona em listas ordenadas
        # Assume que a classe Materia tem um método listar_topicos()
        lista_topicos_ordenada = sorted(materia.listar_topicos())
        
        baixo = 0
        alto = len(lista_topicos_ordenada) - 1

        while baixo <= alto:
            meio = (baixo + alto) // 2
            chute = lista_topicos_ordenada[meio]
            if chute == nome_topico:
                return f"Tópico '{nome_topico}' encontrado via Busca Binária!"
            if chute > nome_topico:
                alto = meio - 1
            else:
                baixo = meio + 1
        return f"Tópico '{nome_topico}' não encontrado."
