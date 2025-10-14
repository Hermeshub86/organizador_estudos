# app_streamlit.py
from collections import deque
import streamlit as st
from src.nucleo.materia import Materia
from src.nucleo.topico import Topico
from src.gerenciamento.gerenciador_estudo import GerenciadorEstudo

# --- Classes de Exemplo (para o código rodar de forma independente) ---
# Adicionei estas classes para que o exemplo seja executável.
# Você deve remover esta seção e usar seus imports originais.
class Topico:
    def __init__(self, nome, pre_requisitos=None):
        self.nome = nome
        self.pre_requisitos = pre_requisitos if pre_requisitos else []

class Materia:
    def __init__(self, nome):
        self.nome = nome
        self.topicos = {}

    def adicionar_topico(self, topico):
        self.topicos[topico.nome] = topico

    def listar_topicos(self):
        return sorted(list(self.topicos.keys())) # CORREÇÃO LÓGICA: Retornar lista ordenada

class GerenciadorEstudo:
    def __init__(self):
        self._materias = {}

    def adicionar_materia(self, materia):
        self._materias[materia.nome] = materia

    def obter_plano_de_estudo(self, nome_materia, topico_final):
        # Simulação de uma busca em largura (BFS)
        if nome_materia not in self._materias:
            return ["Matéria não encontrada."]
        materia = self._materias[nome_materia]
        if topico_final not in materia.topicos:
            return ["Tópico final não encontrado."]
        
        caminho = []
        fila = [materia.topicos[topico_final]]
        visitados = {topico_final}

        while fila:
            topico_atual = fila.pop(0)
            caminho.insert(0, topico_atual.nome)
            for pre_req in topico_atual.pre_requisitos:
                if pre_req not in visitados:
                    visitados.add(pre_req)
                    if pre_req in materia.topicos:
                        fila.append(materia.topicos[pre_req])
        return caminho

    def busca_binaria_topico(self, nome_materia, topico_nome):
        # A busca binária precisa de uma lista ORDENADA.
        topicos_ordenados = self._materias[nome_materia].listar_topicos()
        
        esquerda, direita = 0, len(topicos_ordenados) - 1
        while esquerda <= direita:
            meio = (esquerda + direita) // 2
            if topicos_ordenados[meio] == topico_nome:
                return f"'{topico_nome}' encontrado na matéria '{nome_materia}'!"
            elif topicos_ordenados[meio] < topico_nome:
                esquerda = meio + 1
            else:
                direita = meio - 1
        return f"'{topico_nome}' não foi encontrado."

# --- Fim das Classes de Exemplo ---


# Função para inicializar o estado da aplicação
def inicializar_gerenciador():
    if 'gerenciador' not in st.session_state:
        gerenciador = GerenciadorEstudo()
        
        # --- Dados de Exemplo ---
        # Matéria de Direito Constitucional com dependências
        dc = Materia("Direito Constitucional")
        dc.adicionar_topico(Topico("Princípios Fundamentais"))
        dc.adicionar_topico(Topico("Direitos e Garantias Fundamentais", pre_requisitos=["Princípios Fundamentais"]))
        dc.adicionar_topico(Topico("Habeas Corpus", pre_requisitos=["Direitos e Garantias Fundamentais"]))
        
        # Matéria de Português
        port = Materia("Português")
        port.adicionar_topico(Topico("Ortografia"))
        port.adicionar_topico(Topico("Acentuação", pre_requisitos=["Ortografia"]))
        port.adicionar_topico(Topico("Crase", pre_requisitos=["Acentuação"]))

        gerenciador.adicionar_materia(dc)
        gerenciador.adicionar_materia(port)
        st.session_state['gerenciador'] = gerenciador

# Inicializa o gerenciador na sessão
inicializar_gerenciador()
gerenciador = st.session_state['gerenciador']

# --- Interface Gráfica com Streamlit ---
st.title("🚀 Organizador de Estudos para Concursos")

st.markdown("Use as opções abaixo para montar seu plano de estudos e pesquisar tópicos.")

# --- Seção 1: Gerar Plano de Estudo com BFS ---
st.header("1. Monte seu Plano de Estudo")
st.info("Esta seção usa Pesquisa em Largura (BFS) para encontrar a ordem correta de estudos com base nos pré-requisitos.")

col1, col2 = st.columns(2)

with col1:
    materia_selecionada_plano = st.selectbox(
        "Selecione a Matéria:",
        options=list(gerenciador._materias.keys()),
        key="plano_materia"
    ) # CORREÇÃO DE SINTAXE: O parêntese deve fechar na mesma linha ou após os argumentos.

if materia_selecionada_plano:
    topicos_da_materia = gerenciador._materias[materia_selecionada_plano].listar_topicos()
    with col2:
        topico_final_plano = st.selectbox(
            "Qual seu objetivo final?",
            options=topicos_da_materia,
            key="plano_topico"
        )

if st.button("Gerar Plano de Estudo"):
    if materia_selecionada_plano and 'topico_final_plano' in st.session_state and st.session_state.topico_final_plano:
        plano = gerenciador.obter_plano_de_estudo(materia_selecionada_plano, st.session_state.topico_final_plano)
        st.success("Plano de estudo gerado com sucesso!")
        st.write(" ➔ ".join(plano))

st.divider()

# --- Seção 2: Buscar Tópico com Busca Binária ---
st.header("2. Pesquisar Tópico")
st.warning("Aqui usamos a Busca Binária, um algoritmo eficiente (O(log n)) para encontrar tópicos rapidamente.")

materia_selecionada_busca = st.radio(
    "Selecione a matéria para busca:",
    options=list(gerenciador._materias.keys()),
    key="busca_materia"
) # CORREÇÃO DE SINTAXE: O parêntese deve fechar na mesma linha ou após os argumentos.

if materia_selecionada_busca:
    topico_buscado = st.text_input("Digite o nome exato do tópico que deseja buscar:")
    
    if st.button("Buscar Tópico"):
        if topico_buscado:
            resultado = gerenciador.busca_binaria_topico(materia_selecionada_busca, topico_buscado)
            st.write(resultado)
        else:
            st.error("Por favor, digite o nome de um tópico.")
