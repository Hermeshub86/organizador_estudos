# .src/nucleo/topico.py

class Topico:
    
    def __init__(self, nome: str, pre_requisitos: list = None):
        self._nome = nome
      
        self.pre_requisitos = pre_requisitos if pre_requisitos else []

    @property
    def nome(self) -> str:
        return self._nome

    def __str__(self):
        return f"Tópico: {self.nome}"