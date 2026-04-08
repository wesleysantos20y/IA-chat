"""
Configurações do Panda IA
"""

# ============================
# Configurações do Modelo
# ============================

MODEL = "gpt-3.5-turbo"  # Modelo OpenAI
# Alternativas: "gpt-4", "gpt-4-turbo-preview"

TEMPERATURE = 0.7  # Controla criatividade (0-2)
# 0 = Determinístico, 1 = Normal, 2 = Muito criativo

MAX_TOKENS = 2000  # Máximo de tokens na resposta

TOP_P = 0.9  # Probabilidade acumulada de tokens Top P


# ============================
# Prompt do Sistema
# ============================

SYSTEM_PROMPT = """Você é um assistente de IA amigável e útil.
Responda com clareza e de forma concisa.
Sempre mantenha um tom profissional mas acessível."""


# ============================
# Configurações de Timeout
# ============================

REQUEST_TIMEOUT = 30  # Segundos

RETRY_ATTEMPTS = 3  # Tentativas em caso de erro


# ============================
# Configurações de Conversação
# ============================

MEMORY_SIZE = 50  # Número de mensagens anteriores para manter (aumentado para mais contexto)


# ============================
# Estilos de Saída
# ============================

SHOW_TIMESTAMPS = True  # Mostrar hora das mensagens
SHOW_TOKEN_COUNT = False  # Mostrar quantidade de tokens usados


# ============================
# Configurações Avançadas
# ============================

FREQUENCY_PENALTY = 0.0  # Reduz repetição (-2 a 2)
PRESENCE_PENALTY = 0.0  # Encoraja novos tópicos (-2 a 2)
