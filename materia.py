# src/nucleo/materia.py

# Supondo que a classe Topico está no mesmo diretório
from .topico import Topico

class Materia:
    """Representa uma matéria de um concurso público."""
    def __init__(self, nome: str):
        self._nome = nome
        # Usando um dicionário (Tabela Hash) para acesso rápido aos tópicos
        self._topicos = {}

    @property
    def nome(self) -> str:
        """Retorna o nome da matéria."""
        return self._nome

    def adicionar_topico(self, topico: Topico):
        """Adiciona um tópico à matéria."""
        if isinstance(topico, Topico):
            # A chave do dicionário é o nome do tópico para acesso O(1) em média
            self._topicos[topico.nome] = topico
        else:
            raise TypeError("Apenas objetos do tipo Topico podem ser adicionados.")

    def listar_topicos(self):
        """
        Retorna uma lista ordenada com os nomes dos tópicos da matéria.
        A ordenação é crucial para o funcionamento da busca binária.
        """
        return sorted(list(self._topicos.keys()))

    def __str__(self):
        """Retorna a representação em string da matéria."""
        return f"Matéria: {self.nome}"
