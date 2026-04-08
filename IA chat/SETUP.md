# 🚀 INSTALAÇÃO E SETUP

## ⚡ Pré-requisitos
- Python 3.8+
- Chave OpenAI (https://platform.openai.com/api-keys)
- Conexão com internet

## 📋 Passo a Passo (5 minutos)

### 1️⃣ Instalar Dependências
```bash
cd "c:\Users\wesley\Desktop\IA chat"
pip install -r requirements.txt
```

Espere concluir (vai instalar: openai, flask, flask-cors, python-dotenv)

### 2️⃣ Configurar API Key
Abra o arquivo `.env` no editor:
```
OPENAI_API_KEY=sk-proj-sua-chave-aqui
```

**Salve o arquivo!**

### 3️⃣ Iniciar o Servidor
```bash
python server.py
```

Você verá:
```
==================================================
🚀 SERVIDOR CHAT IA INICIADO
==================================================
📱 Acesse: http://localhost:5000
==================================================
```

### 4️⃣ Abrir no Navegador
Abra seu navegador e acesse:
```
http://localhost:5000
```

### 5️⃣ Começar a Conversar! 🎉

---

## 🎮 Como Usar a Interface Web

### Enviando Mensagens
1. Digite sua mensagem na caixa de texto
2. Pressione **ENTER** ou clique em **ENVIAR**
3. Aguarde 1-2 segundos pela resposta
4. Aproveite a conversa!

### Mudando de Prompt
1. Clique em **📝 Alterar Prompt**
2. Escolha um dos 8 modos
3. O chat muda de comportamento instantaneamente

### Controles
| Botão | Função |
|-------|--------|
| **📝 Alterar Prompt** | Mudar modo de resposta (8 opções) |
| **🗑️ Limpar Histórico** | Reiniciar conversa (com confirmação) |
| **📊 Estatísticas** | Ver uso de memória e mensagens |
| **💾 Exportar Chat** | Download do histórico em .txt |

### 8 Modos de Prompt Disponíveis

1. **👤 Assistente** (padrão)
   - Amigável e útil
   - Bom para tudo

2. **🎨 Criativo**
   - Imaginativo e original
   - Bom para brainstorming

3. **🔧 Técnico**
   - Preciso e detalhado
   - Bom para programação

4. **👨‍🏫 Professor**
   - Didático e paciente
   - Bom para aprender

5. **📚 Pesquisador**
   - Acadêmico e crítico
   - Bom para análise

6. **💪 Coach**
   - Motivacional
   - Bom para inspiração

7. **⚡ Minimalista**
   - Breve e direto
   - Bom para respostas rápidas

8. **📖 Detalhado**
   - Completo e profundo
   - Bom para compreensão total

---

## 🔴 Se algo der errado

### Erro: "ModuleNotFoundError: No module named 'flask'"
```bash
pip install flask flask-cors
```

### Erro: "OPENAI_API_KEY not found"
- Verifique se `.env` existe
- Verifique se tem a chave dentro
- Não coloque aspas: `sk-proj-xxx` (não "sk-proj-xxx")

### Erro: "Porta 5000 já em uso"
Um servidor já está usando a porta. Opções:
1. Matá-lo (se souber qual é)
2. Usar outra porta, editar `server.py`:
   ```python
   app.run(port=8000)  # Use 8000 em vez de 5000
   ```

### Erro: "Connection refused"
- Verifique se `python server.py` está rodando
- Aguarde 5 segundos e tente novamente
- Verifique firewall/antivírus

### Mensagens vazias ou erros
- Verifique conexão com internet
- Verifique se API key é válida
- Verifique quota de uso (não excedeu?)

---

## 💡 Dica: Abra 2 Abas

Para melhor experiência:
1. Aba 1: http://localhost:5000 (Chat web)
2. Aba 2: http://localhost:5000 (Outra sessão, outro histórico)

Cada aba tem seu próprio histórico!

---

## ✅ Validação

Para confirmar que tudo está funcionando:
```bash
python test_chat.py
```

Você deve ver: ✅ TODOS OS TESTES PASSARAM!

---

## 🎓 Exemplos

Ver exemplos de código Python:
```bash
python example.py
```

---

## 📊 Ver Informações do Projeto

```bash
python project_info.py
```

---

## 📈 Status Completo

```bash
python status.py
```

---

## 🎯 Próximos Passos

Depois que tudo estiver funcionando:

1. **Explore os prompts** - Teste todos os 8 modos
2. **Converse longamente** - Teste a memória de 50 msgs
3. **Exporte chats** - Salve conversas importantes
4. **Use a API** - Se quiser integrar em outro app

---

## 🆘 Suporte

Se tiver problemas:
1. Verifique QUICK_START.md
2. Verifique README.md
3. Rode test_chat.py
4. Verifique os examples.py

---

**Pronto! Agora você pode começar a usar seu Chat IA! 🚀**
