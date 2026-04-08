# 🐼 Panda IA com OpenAI

Um chat interativo com IA usando a API OpenAI GPT, com suporte a histórico, múltiplos prompts e funcionalidades avançadas.

## 📋 Características

✅ Chat em tempo real com GPT-3.5-turbo (ou GPT-4)
✅ Gerenciamento de histórico de conversa
✅ Múltiplos modos de prompt (Assistente, Criativo, Técnico, Professor, etc)
✅ Detecção simples de idioma
✅ Formatação inteligente de respostas
✅ Configurações flexíveis
✅ Tratamento de erros

## 🚀 Setup Rápido

### 1. Clonar/Preparar o projeto
```bash
cd "c:\Users\wesley\Desktop\IA chat"
```

### 2. Instalar dependências
```bash
pip install -r requirements.txt
```

### 3. Configurar API Key
Abra o arquivo `.env`:
```
OPENAI_API_KEY=sua_chave_aqui
```

**Nunca compartilhe sua chave!** Já existe `.gitignore` para proteger.

### 4. Executar
```bash
python main.py
```

## 📁 Estrutura do Projeto

```
Panda IA/
├── main.py              # Arquivo principal
├── config.py            # Configurações da IA
├── .env                 # Variáveis de ambiente (IGNORADO)
├── requirements.txt     # Dependências
├── .gitignore          # Arquivos ignorados pelo git
│
├── chat/
│   ├── __init__.py      # Package
│   ├── engine.py        # Engine principal do chat
│   ├── memory.py        # Gerenciamento de memória
│   └── prompts.py       # Prompts do sistema
│
└── utils/
    ├── __init__.py      # Package
    └── helpers.py       # Funções utilitárias
```

## ⚙️ Configurações Disponíveis

Edite `config.py` para personalizar:

```python
MODEL = "gpt-3.5-turbo"     # Modelo da IA
TEMPERATURE = 0.7           # Criatividade (0-2)
MAX_TOKENS = 2000           # Limite de resposta
SYSTEM_PROMPT = "..."       # Comportamento da IA
MEMORY_SIZE = 10            # Mensagens a manter
REQUEST_TIMEOUT = 30        # Timeout em segundos
```

## 💬 Prompts Disponíveis

O projeto inclui 8 prompts pré-configurados:

| Prompt | Descrição |
|--------|-----------|
| **assistente** | Amigável e útil |
| **criativo** | Imaginativo, fora da caixa |
| **tecnico** | Preciso e detalhado |
| **professor** | Didático e paciente |
| **pesquisador** | Acadêmico e crítico |
| **coach** | Motivacional e inspirador |
| **minimalista** | Breve e conciso |
| **detalhado** | Completo e minucioso |

## 🛠️ Funções Utilitárias

### `utils/helpers.py`

```python
from utils import (
    validar_entrada,        # Valida entrada do usuário
    sanitizar_entrada,      # Remove espaços extras
    formatar_resposta,      # Formata para melhor leitura
    carregar_historico,     # Carrega histórico de arquivo
    salvar_historico,       # Salva histórico
    contar_tokens_estimado, # Estima tokens usados
    detectar_idioma_simples,# Deteta português/inglês
)
```

### `chat/engine.py`

```python
from chat.engine import ChatIA

# Inicializar
ia = ChatIA()

# Enviar mensagem
resposta = ia.enviar_mensagem("Olá!")

# Ver histórico
historico = ia.obter_historico()

# Mudar prompt
ia.definir_system_prompt("novo prompt aqui")

# Limpar histórico
ia.limpar_historico()
```

### `chat/prompts.py`

```python
from chat.prompts import (
    obter_prompt,           # Obter um prompt
    listar_prompts,         # Listar todos
    exibir_prompts_disponiveis,  # Exibir formatado
    criar_prompt_customizado,    # Criar novo
)
```

## 📊 Exemplo de Uso Avançado

```python
from chat.engine import ChatIA
from chat.prompts import obter_prompt

# Inicializar IA
ia = ChatIA()

# Mudar para modo técnico
prompt_tecnico = obter_prompt("tecnico")
ia.definir_system_prompt(prompt_tecnico)

# Conversa
respostas = []
while True:
    pergunta = input("Você: ")
    if pergunta.lower() == "exit":
        break
    
    resposta = ia.enviar_mensagem(pergunta)
    if resposta:
        respostas.append(resposta)
        print(f"IA: {resposta}\n")

# Ver estatísticas
info = ia.obter_info_memoria()
print(f"Mensagens: {info['mensagens_armazenadas']}")
```

## 🐛 Troubleshooting

### Erro: "OPENAI_API_KEY not found"
- Verifique se o arquivo `.env` existe
- Adicione sua chave: `OPENAI_API_KEY=sk-proj-...`

### Erro: "rate limit exceeded"
- Aguarde alguns minutos antes de enviar novamente
- Reduza `max_tokens` em `config.py`

### Respostas cortadas
- Aumente `MAX_TOKENS` em `config.py`

## 📝 Licença

Projeto pessoal. Uso livre.

## 🤝 Status

Projeto em desenvolvimento ativo.

---

**Criado com ❤️ para aprendizado de IA**
