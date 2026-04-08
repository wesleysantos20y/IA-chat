# 🚀 Guia Rápido - Chat IA Web

## 📋 O que foi criado?

✅ **site ia.html** - Interface web bonita e responsiva
✅ **server.py** - Servidor Flask conectado à IA
✅ **API REST** - Endpoints para chat, histórico, prompts
✅ **50+ mensagens de memória** - Conversas mais longas com contexto

---

## ⚡ Setup Rápido (2 minutos)

### 1️⃣ Instalar dependências
```bash
pip install -r requirements.txt
```

### 2️⃣ Configurar .env
Abra `.env` e adicione sua chave:
```
OPENAI_API_KEY=sk-proj-sua-chave-aqui
```

### 3️⃣ Iniciar o servidor
```bash
python server.py
```

### 4️⃣ Acessar no navegador
```
http://localhost:5000
```

---

## 🎮 Funcionalidades

### 💬 Chat em Tempo Real
- Digite mensagens
- Enter para enviar
- Shift+Enter para nova linha

### 📝 8 Modos de Prompt
- **Assistente** - Amigável e útil
- **Criativo** - Imaginativo
- **Técnico** - Preciso e detalhado
- **Professor** - Didático
- **Pesquisador** - Acadêmico
- **Coach** - Motivacional
- **Minimalista** - Breve
- **Detalhado** - Completo

### 🎨 Interface
- Design modernizado
- Responsive (mobile/desktop)
- Animações suaves
- Dark/Light friendly

### 📊 Controles
| Botão | Função |
|-------|--------|
| 📝 Alterar Prompt | Trocar modo de resposta |
| 🗑️ Limpar Histórico | Reset da conversa |
| 📊 Estatísticas | Ver uso de memória |
| 💾 Exportar Chat | Download do histórico |

---

## 🔌 API REST

### POST /api/chat
Enviar mensagem
```json
{
  "message": "Olá!",
  "session_id": "default"
}
```

Resposta:
```json
{
  "response": "Olá! Como posso ajudar?",
  "timestamp": "2026-04-07T10:30:00",
  "message_count": 10
}
```

### GET /api/history
Obter histórico completo

### POST /api/clear-history
Limpar histórico

### POST /api/set-prompt
Alterar prompt
```json
{
  "prompt_name": "tecnico"
}
```

### GET /api/stats
Estatísticas de memória

### GET /api/health
Status da API

---

## 🛠️ Troubleshooting

### ❌ "ModuleNotFoundError: No module named 'flask'"
```bash
pip install flask flask-cors
```

### ❌ Porta 5000 já em uso?
Mude em `server.py`:
```python
app.run(port=8000)  # Ou outra porta
```

### ❌ CORS error?
Já está configurado no `server.py`

### ❌ Mensagens vazias?
Verifique se a API key está correta em `.env`

---

## 📈 Melhorias Implementadas

| Aspecto | Antes | Depois |
|--------|-------|--------|
| Memória | 10 mensagens | 50 mensagens |
| Interface | Terminal | Web moderna |
| Prompts | 1 modo | 8 modos |
| Histórico | Apenas em memória | Exportável |
| Acesso | Linha de comando | Navegador |

---

## 🚀 Próximas Melhorias (Opcionais)

- [ ] Login de usuários
- [ ] Múltiplas sessões
- [ ] Persistência em banco de dados
- [ ] Suporte a upload de arquivos
- [ ] Voice chat
- [ ] Integração com outras LLMs

---

## 📝 Exemplo de Uso

1. Abra `http://localhost:5000`
2. Clique em "📝 Alterar Prompt" → Escolha "Técnico"
3. Digite sua pergunta sobre programação
4. Aproveite a resposta detalhada!
5. Exporte o chat quando quiser: "💾 Exportar Chat"

---

**Pronto para usar!** 🎉
