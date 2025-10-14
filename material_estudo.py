# .src/nucleo/material_estudo.py

from abc import ABC, abstractmethod

class MaterialEstudo(ABC):
    """Classe base abstrata para materiais de estudo."""
    def __init__(self, titulo: str, materia: str):
        self._titulo = titulo
        self._materia = materia

    @property
    def titulo(self) -> str:
        return self._titulo

    @abstractmethod
    def exibir_info(self):
        """Exibe informações sobre o material de estudo."""
        pass

class PDF(MaterialEstudo):
    """Representa um material de estudo em PDF."""
    def __init__(self, titulo: str, materia: str, caminho_arquivo: str):
        super().__init__(titulo, materia)
        self.caminho_arquivo = caminho_arquivo

    def exibir_info(self):
        return f"PDF: {self.titulo} ({self._materia}) - Local: {self.caminho_arquivo}"

class Video(MaterialEstudo):
    """Representa um material de estudo em Vídeo."""
    def __init__(self, titulo: str, materia: str, url: str):
        super().__init__(titulo, materia)
        self.url = url

    def exibir_info(self):
        return f"Vídeo: {self.titulo} ({self._materia}) - URL: {self.url}"