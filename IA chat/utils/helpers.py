"""
Funções utilitárias para o Chat IA
"""

import os
import json
from datetime import datetime
from typing import List, Dict, Optional


# ============================
# Validação de Entrada
# ============================

def validar_entrada(texto: str, min_length: int = 1) -> bool:
    """
    Valida se a entrada do usuário é válida
    
    Args:
        texto: Texto a validar
        min_length: Comprimento mínimo
    
    Returns:
        True se válido, False caso contrário
    """
    if not texto or len(texto.strip()) < min_length:
        return False
    return True


def sanitizar_entrada(texto: str) -> str:
    """
    Remove espaços em branco desnecessários
    
    Args:
        texto: Texto a sanitizar
    
    Returns:
        Texto sanitizado
    """
    return texto.strip()


# ============================
# Formatação de Saída
# ============================

def formatar_resposta(resposta: str, max_width: int = 80) -> str:
    """
    Formata a resposta da IA para melhor legibilidade
    
    Args:
        resposta: Texto da resposta
        max_width: Largura máxima da linha
    
    Returns:
        Resposta formatada
    """
    # Quebra linhas longas
    linhas = []
    for paragrafo in resposta.split('\n'):
        if len(paragrafo) <= max_width:
            linhas.append(paragrafo)
        else:
            palavras = paragrafo.split()
            linha_atual = ""
            for palavra in palavras:
                if len(linha_atual) + len(palavra) + 1 <= max_width:
                    linha_atual += palavra + " "
                else:
                    if linha_atual:
                        linhas.append(linha_atual.strip())
                    linha_atual = palavra + " "
            if linha_atual:
                linhas.append(linha_atual.strip())
    
    return "\n".join(linhas)


def adicionar_timestamp(mensagem: str) -> str:
    """
    Adiciona timestamp à mensagem
    
    Args:
        mensagem: Mensagem original
    
    Returns:
        Mensagem com timestamp
    """
    timestamp = datetime.now().strftime("%H:%M:%S")
    return f"[{timestamp}] {mensagem}"


# ============================
# Gerenciamento de Histórico
# ============================

def carregar_historico(arquivo: str = "chat_history.json") -> List[Dict]:
    """
    Carrega histórico de conversa do arquivo
    
    Args:
        arquivo: Nome do arquivo de histórico
    
    Returns:
        Lista de mensagens do histórico
    """
    if os.path.exists(arquivo):
        try:
            with open(arquivo, 'r', encoding='utf-8') as f:
                return json.load(f)
        except (json.JSONDecodeError, IOError):
            return []
    return []


def salvar_historico(mensagens: List[Dict], arquivo: str = "chat_history.json") -> bool:
    """
    Salva histórico de conversa em arquivo
    
    Args:
        mensagens: Lista de mensagens a salvar
        arquivo: Nome do arquivo de histórico
    
    Returns:
        True se salvo com sucesso, False caso contrário
    """
    try:
        with open(arquivo, 'w', encoding='utf-8') as f:
            json.dump(mensagens, f, ensure_ascii=False, indent=2)
        return True
    except IOError as e:
        print(f"❌ Erro ao salvar histórico: {e}")
        return False


def adicionar_mensagem_historico(
    mensagens: List[Dict],
    role: str,
    content: str,
    timestamp: Optional[str] = None
) -> List[Dict]:
    """
    Adiciona uma mensagem ao histórico
    
    Args:
        mensagens: Lista atual de mensagens
        role: Papel ('user' ou 'assistant')
        content: Conteúdo da mensagem
        timestamp: Timestamp (opcional)
    
    Returns:
        Lista atualizada de mensagens
    """
    mensagem = {
        "role": role,
        "content": content,
        "timestamp": timestamp or datetime.now().isoformat()
    }
    mensagens.append(mensagem)
    return mensagens


def limpar_historico(arquivo: str = "chat_history.json") -> bool:
    """
    Limpa o histórico de conversa
    
    Args:
        arquivo: Nome do arquivo de histórico
    
    Returns:
        True se limpo com sucesso
    """
    try:
        with open(arquivo, 'w', encoding='utf-8') as f:
            json.dump([], f)
        print("✅ Histórico limpo com sucesso!")
        return True
    except IOError as e:
        print(f"❌ Erro ao limpar histórico: {e}")
        return False


# ============================
# Análise de Mensagens
# ============================

def contar_tokens_estimado(texto: str) -> int:
    """
    Estima número de tokens (aproximado)
    
    Args:
        texto: Texto a contar
    
    Returns:
        Número aproximado de tokens
    """
    # Aproximação: ~4 caracteres = 1 token
    return len(texto) // 4


def detectar_idioma_simples(texto: str) -> str:
    """
    Detecção simples de idioma
    
    Args:
        texto: Texto a analisar
    
    Returns:
        'pt' para português, 'en' para inglês, 'outro' para outros
    """
    palavras_pt = ['é', 'à', 'ção', 'ão', 'ido', 'ada', 'agem', 'mente']
    palavras_en = ['the', 'and', 'is', 'are', 'have', 'to', 'of', 'for']
    
    texto_lower = texto.lower()
    
    count_pt = sum(1 for palavra in palavras_pt if palavra in texto_lower)
    count_en = sum(1 for palavra in palavras_en if palavra in texto_lower)
    
    if count_pt > count_en:
        return 'pt'
    elif count_en > count_pt:
        return 'en'
    else:
        return 'outro'


# ============================
# Utilitários Gerais
# ============================

def exibir_menu() -> str:
    """
    Exibe menu de opções
    
    Returns:
        Opção selecionada
    """
    print("\n" + "="*40)
    print("📋 OPÇÕES:")
    print("="*40)
    print("1. Chat normal")
    print("2. Ver histórico")
    print("3. Limpar histórico")
    print("4. Exit")
    print("="*40)
    
    opcao = input("Escolha uma opção (1-4): ").strip()
    return opcao


def criar_pasta_dados() -> None:
    """Cria pasta 'data' se não existir"""
    if not os.path.exists("data"):
        os.makedirs("data")
        print("📁 Pasta 'data' criada!")


def exibir_info_sessao() -> None:
    """Exibe informações da sessão"""
    print("\n" + "="*40)
    print("ℹ️  INFORMAÇÕES DA SESSÃO")
    print("="*40)
    print(f"Data/Hora: {datetime.now().strftime('%d/%m/%Y %H:%M:%S')}")
    print(f"Diretório: {os.getcwd()}")
    print("="*40 + "\n")
