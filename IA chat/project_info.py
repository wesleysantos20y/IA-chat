"""
Estrutura do Projeto Chat IA
Execute: python project_info.py
"""

import os
from pathlib import Path

def exibir_estrutura():
    """Exibe a estrutura do projeto"""
    
    estrutura = """
╔════════════════════════════════════════════════════════════════╗
║              🐼 PANDA IA - ESTRUTURA DO PROJETO                 ║
╚════════════════════════════════════════════════════════════════╝

IA chat/
│
├─── 🌐 INTERFACE WEB
│    ├─ site ia.html ..................... Chat web responsivo
│    └─ server.py ........................ Servidor Flask
│
├─── 🐍 CORE PYTHON
│    ├─ main.py .......................... Interface CLI
│    ├─ config.py ........................ Configurações centralizadas
│    └─ requirements.txt ................. Dependências
│
├─── 📦 chat/ (Package)
│    ├─ __init__.py
│    ├─ engine.py ........................ ChatIA (classe principal)
│    ├─ memory.py ........................ Gerenciamento de memória
│    └─ prompts.py ....................... 8 prompts pré-configurados
│
├─── 🛠 utils/ (Package)
│    ├─ __init__.py
│    └─ helpers.py ....................... 15+ funções utilitárias
│
├─── 📚 DOCUMENTOS
│    ├─ README.md ........................ Documentação completa
│    ├─ QUICK_START.md ................... Guia rápido
│    ├─ example.py ....................... 7 exemplos funcionais
│    └─ test_chat.py ..................... Suite de testes (6 testes)
│
├─── ⚙️ CONFIGURAÇÃO
│    ├─ .env ............................. API Key (segura)
│    └─ .gitignore ....................... Arquivos ignorados
│
└─── 📁 data/ (Auto-criado)
     └─ [Históricos salvos]

╔════════════════════════════════════════════════════════════════╗
║                    📊 ESTATÍSTICAS DO PROJETO                   ║
╚════════════════════════════════════════════════════════════════╝

📝 Arquivos Python:
   ✓ 7 arquivos principais
   ✓ 2 packages (chat/, utils/)
   ✓ ~1500 linhas de código

🎨 Interface:
   ✓ 1 página HTML (site ia.html)
   ✓ 500+ linhas CSS/JavaScript
   ✓ 8 componentes interativos
   ✓ Totalmente responsivo

🤖 Funcionalidades:
   ✓ Chat em tempo real
   ✓ 8 modos de prompt
   ✓ Memória: 50 mensagens
   ✓ Histórico exportável
   ✓ API REST (6 endpoints)
   ✓ Validação de entrada
   ✓ Tratamento de erros

🔌 Tecnologias:
   ✓ OpenAI GPT API
   ✓ Flask + CORS
   ✓ Python 3.8+
   ✓ JavaScript vanilla

╔════════════════════════════════════════════════════════════════╗
║              🚀 COMO USAR (PASSO A PASSO)                       ║
╚════════════════════════════════════════════════════════════════╝

1️⃣ PREPARAÇÃO
   ├─ pip install -r requirements.txt
   ├─ Adicione API key no .env
   └─ ✓ Pronto!

2️⃣ INTERFACE WEB (Recomendado)
   ├─ python server.py
   ├─ Abra: http://localhost:5000
   └─ Aproveite! 🎉

3️⃣ INTERFACE CLI (Alternativa)
   ├─ python main.py
   └─ Escolha as opções no menu

4️⃣ TESTES (Validação)
   ├─ python test_chat.py
   └─ Verifica se tudo está ok

5️⃣ EXEMPLOS (Aprendizado)
   ├─ python example.py
   └─ Veja 7 exemplos práticos

╔════════════════════════════════════════════════════════════════╗
║              📋 FUNCIONALIDADES PRINCIPAIS                      ║
╚════════════════════════════════════════════════════════════════╝

💬 CHAT
   • Mensagens em tempo real
   • Contexto persistente
   • Múltiplas sessões

🎯 PROMPTS (8 modos)
   • Assistente (padrão)
   • Criativo
   • Técnico
   • Professor
   • Pesquisador
   • Coach
   • Minimalista
   • Detalhado

📊 CONTROLES
   • Alterar prompt
   • Ver histórico
   • Limpar conversa
   • Exportar chat
   • Ver estatísticas

🔒 SEGURANÇA
   • API key em .env (nunca commit)
   • .gitignore configurado
   • Sanitização de entrada
   • Tratamento de erros

╔════════════════════════════════════════════════════════════════╗
║           🔗 API REST (Endpoints disponíveis)                  ║
╚════════════════════════════════════════════════════════════════╝

POST /api/chat
   → Enviar mensagem para IA

GET /api/history
   → Obter histórico completo

POST /api/clear-history
   → Limpar histórico

POST /api/set-prompt
   → Alterar prompt do sistema

GET /api/stats
   → Estatísticas de memória

GET /api/health
   → Status da API

╔════════════════════════════════════════════════════════════════╗
║                   💡 DICAS E TRUQUES                            ║
╚════════════════════════════════════════════════════════════════╝

✨ Mude para modo técnico para perguntas sobre programação
✨ Use modo professor para aprender novos conceitos
✨ Cole textos longos no chat e peça análise
✨ Exporte conversas importantes
✨ Execute test_chat.py para validar setup
✨ Veja example.py para casos de uso avançados

╔════════════════════════════════════════════════════════════════╗
║                 🎯 PRÓXIMOS PASSOS OPCIONAIS                    ║
╚════════════════════════════════════════════════════════════════╝

[ ] Adicionar autenticação de usuário
[ ] Persistência em banco de dados
[ ] Suporte a múltiplas LLMs
[ ] Upload de arquivos
[ ] Chat por voz
[ ] Deploy na nuvem
[ ] Hot reload do servidor
[ ] Cache de respostas

╔════════════════════════════════════════════════════════════════╗
║                     ✅ TUDO PRONTO!                             ║
║  Seu Chat IA está 100% funcional e pronto para usar 🚀         ║
╚════════════════════════════════════════════════════════════════╝
"""
    
    print(estrutura)


if __name__ == "__main__":
    exibir_estrutura()
