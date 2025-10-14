# scripts/main_cli.py

# Os imports devem funcionar quando o script é executado como um módulo
# a partir da raiz do projeto.
from src.nucleo.materia import Materia
from src.nucleo.topico import Topico
from src.gerenciamento.gerenciador_estudo import GerenciadorEstudo

def setup_dados(gerenciador):
    """Configura dados de exemplo."""
    # Matéria de Direito Constitucional com dependências
    dc = Materia("Direito Constitucional")
    dc.adicionar_topico(Topico("Princípios Fundamentais"))
    dc.adicionar_topico(Topico("Direitos e Garantias Fundamentais", pre_requisitos=["Princípios Fundamentais"]))
    dc.adicionar_topico(Topico("Habeas Corpus", pre_requisitos=["Direitos e Garantias Fundamentais"]))
    
    gerenciador.adicionar_materia(dc)
    return gerenciador

def main():
    """Função principal para executar a demonstração via CLI."""
    gerenciador = GerenciadorEstudo()
    gerenciador = setup_dados(gerenciador)

    print("--- DEMONSTRAÇÃO DO ORGANIZADOR DE ESTUDOS (CLI) ---")

    # 1. Pesquisa em Largura para Plano de Estudo
    print("\n[PESQUISA EM LARGURA (BFS)]")
    plano = gerenciador.obter_plano_de_estudo("Direito Constitucional", "Habeas Corpus")
    print(f"Plano de estudo sugerido para 'Habeas Corpus': {' -> '.join(plano)}")

    # 2. Recursão para contar tópicos
    print("\n[RECURSÃO]")
    total_topicos = gerenciador.contar_topicos_recursivamente("Direito Constitucional")
    print(f"Total de tópicos em Direito Constitucional (contagem recursiva): {total_topicos}")

    # 3. Busca Binária para encontrar um tópico
    print("\n[BUSCA BINÁRIA]")
    resultado_busca = gerenciador.busca_binaria_topico("Direito Constitucional", "Princípios Fundamentais")
    print(resultado_busca)
    resultado_busca_falha = gerenciador.busca_binaria_topico("Direito Constitucional", "Direito Penal")
    print(resultado_busca_falha)

if __name__ == "__main__":
    main()

