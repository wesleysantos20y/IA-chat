"""
Engine do Chat IA - Lógica principal
"""

from openai import OpenAI
import os
from typing import Optional, Dict, Any
from dotenv import load_dotenv
from config import (
    MODEL, TEMPERATURE, MAX_TOKENS, TOP_P,
    SYSTEM_PROMPT, REQUEST_TIMEOUT, FREQUENCY_PENALTY, PRESENCE_PENALTY
)
from chat.memory import MemoriaConversa


class ChatIA:
    """
    Engine principal do Chat IA
    """
    
    def __init__(self):
        """Inicializa o Chat IA"""
        load_dotenv()
        self.api_key = os.getenv("OPENAI_API_KEY")
        
        if not self.api_key:
            raise ValueError("❌ OPENAI_API_KEY not found in .env file")
        
        self.client = OpenAI(api_key=self.api_key)
        self.memoria = MemoriaConversa()
        self.system_prompt = SYSTEM_PROMPT
    
    def enviar_mensagem(self, mensagem_usuario: str) -> Optional[str]:
        """
        Envia uma mensagem e recebe resposta da IA
        
        Args:
            mensagem_usuario: Mensagem do usuário
        
        Returns:
            Resposta da IA ou None se houver erro
        """
        try:
            # Adiciona mensagem do usuário à memória
            self.memoria.adicionar_mensagem("user", mensagem_usuario)
            
            # Prepara mensagens para enviar à API
            mensagens = [
                {"role": "system", "content": self.system_prompt},
            ] + self.memoria.obter_contexto_para_api()
            
            # Envia para a API
            response = self.client.chat.completions.create(
                model=MODEL,
                messages=mensagens,
                temperature=TEMPERATURE,
                max_tokens=MAX_TOKENS,
                top_p=TOP_P,
                timeout=REQUEST_TIMEOUT,
                frequency_penalty=FREQUENCY_PENALTY,
                presence_penalty=PRESENCE_PENALTY
            )
            
            # Extrai resposta
            resposta = response.choices[0].message.content
            
            # Adiciona resposta da IA à memória
            self.memoria.adicionar_mensagem("assistant", resposta)
            
            return resposta
        
        except Exception as e:
            print(f"❌ Erro ao enviar mensagem: {e}")
            return None
    
    def obter_historico(self) -> list:
        """
        Retorna o histórico de conversa
        
        Returns:
            Lista de mensagens
        """
        return self.memoria.obter_historico()
    
    def obter_ultimam_mensagens(self, n: int) -> list:
        """
        Retorna as últimas N mensagens
        
        Args:
            n: Número de mensagens
        
        Returns:
            Lista das últimas N mensagens
        """
        return self.memoria.obter_ultimas_mensagens(n)
    
    def limpar_historico(self) -> None:
        """Limpa o histórico de conversa"""
        self.memoria.limpar_memoria()
        print("🗑️  Histórico limpo com sucesso!")
    
    def definir_system_prompt(self, novo_prompt: str) -> None:
        """
        Define um novo system prompt
        
        Args:
            novo_prompt: Novo system prompt
        """
        self.system_prompt = novo_prompt
        print("✅ System prompt atualizado!")
    
    def obter_info_memoria(self) -> Dict[str, Any]:
        """
        Retorna informações sobre a memória
        
        Returns:
            Dicionário com informações
        """
        return {
            "mensagens_armazenadas": self.memoria.obter_tamanho(),
            "capacidade_maxima": self.memoria.tamanho_maximo,
            "espaco_restante": self.memoria.tamanho_maximo - self.memoria.obter_tamanho()
        }
    
    def __repr__(self) -> str:
        """Representação em string"""
        info = self.obter_info_memoria()
        return f"ChatIA(mensagens={info['mensagens_armazenadas']}, modelo={MODEL})"
