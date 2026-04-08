"""
Gerenciamento de Memória de Conversa
"""

from typing import List, Dict, Optional
from collections import deque
from config import MEMORY_SIZE


class MemoriaConversa:
    """
    Gerencia o histórico de mensagens da conversa
    """
    
    def __init__(self, tamanho_maximo: int = MEMORY_SIZE):
        """
        Inicializa a memória de conversa
        
        Args:
            tamanho_maximo: Número máximo de mensagens a manter
        """
        self.tamanho_maximo = tamanho_maximo
        self.mensagens: deque = deque(maxlen=tamanho_maximo)
    
    def adicionar_mensagem(self, role: str, content: str) -> None:
        """
        Adiciona uma mensagem à memória
        
        Args:
            role: Papel da mensagem ('user' ou 'assistant')
            content: Conteúdo da mensagem
        """
        self.mensagens.append({
            "role": role,
            "content": content
        })
    
    def obter_historico(self) -> List[Dict]:
        """
        Retorna o histórico completo
        
        Returns:
            Lista de mensagens
        """
        return list(self.mensagens)
    
    def obter_ultimas_mensagens(self, n: int) -> List[Dict]:
        """
        Retorna as últimas N mensagens
        
        Args:
            n: Número de mensagens a retornar
        
        Returns:
            Lista das últimas N mensagens
        """
        return list(self.mensagens)[-n:] if n > 0 else []
    
    def limpar_memoria(self) -> None:
        """Limpa toda a memória de conversa"""
        self.mensagens.clear()
    
    def obter_tamanho(self) -> int:
        """
        Retorna o número de mensagens na memória
        
        Returns:
            Número de mensagens
        """
        return len(self.mensagens)
    
    def obter_contexto_para_api(self) -> List[Dict]:
        """
        Retorna o contexto formatado para enviar à API OpenAI
        
        Returns:
            Lista de mensagens para enviar à API
        """
        return self.obter_historico()
    
    def __repr__(self) -> str:
        """Representação em string da memória"""
        return f"MemoriaConversa(mensagens={len(self.mensagens)}, máximo={self.tamanho_maximo})"
