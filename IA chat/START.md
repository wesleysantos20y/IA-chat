# 🚀 COMO INICIAR O SERVIDOR

## ⚡ Forma Rápida (Recomendada)

### Windows PowerShell:
```powershell
python start.py
```

Este script irá:
- ✅ Verificar todas as dependências
- ✅ Verificar se os arquivos existem
- ✅ Verificar configuração do .env
- ✅ Iniciar o servidor automaticamente

---

## 🔴 Se der erro...

### Erro 1: "ModuleNotFoundError: No module named 'flask'"
**Solução:**
```bash
pip install flask flask-cors openai python-dotenv
```

### Erro 2: "site ia.html not found"
**Causa:** Você não está na pasta correta
**Solução:**
```bash
cd "c:\Users\wesley\Desktop\IA chat"
python start.py
```

### Erro 3: "Porta 5000 já em uso"
**Causa:** Você já tem outro server rodando
**Opções:**
1. Matar o outro processo:
   ```bash
   netstat -ano | findstr :5000
   taskkill /PID <PID> /F
   ```
2. Ou mudar a porta em `server.py`:
   ```python
   app.run(port=8000)  # Use 8000 em vez de 5000
   ```

### Erro 4: "OPENAI_API_KEY not configured"
**Solução:**
1. Abra `.env`
2. Substitua `sua_chave_aqui` por sua chave real
3. Salve o arquivo

### Erro 5: "Connection refused"
- Verifique se `python start.py` está rodando
- Aguarde 5 segundos
- Recarregue o navegador

---

## 📋 Checklist Antes de Iniciar

- [ ] Tenho Python 3.8+ instalado? (`python --version`)
- [ ] As dependências estão instaladas? (`pip list`)
- [ ] O arquivo `.env` tem minha chave OpenAI?
- [ ] Estou na pasta correta? (`cd "c:\Users\wesley\Desktop\IA chat"`)
- [ ] Porta 5000 está livre? (`netstat -ano | findstr :5000`)

---

## ✅ Quando tudo estiver OK

Você verá:
```
==================================================
🚀 INICIANDO SERVIDOR...
==================================================

📱 Acesse: http://localhost:5000
🛑 Pressione Ctrl+C para parar

==================================================
```

Depois:
1. Abra seu navegador
2. Acesse `http://localhost:5000`
3. Comece a conversar com a IA! 🎉

---

## 🆘 Ainda não funciona?

### Tente instalar tudo manualmente:

```bash
# 1. Abra PowerShell na pasta do projeto
cd "c:\Users\wesley\Desktop\IA chat"

# 2. Instale as dependências
pip install -r requirements.txt

# 3. Verifique a instalação
pip list | findstr -E "flask|openai"

# 4. Inicie o servidor
python server.py
```

### Se ainda der erro:

Teste cada componente:

```bash
# Testar Python
python --version

# Testar OpenAI
python -c "import openai; print('OK')"

# Testar Flask
python -c "import flask; print('OK')"

# Testar projeto
python test_chat.py
```

---

## 💡 Máquina Virtual Python (Recomendado)

Se tiver muitos problemas, crie uma environment limpa:

```bash
# Criar
python -m venv venv

# Ativar (Windows)
venv\Scripts\activate

# Ativar (Mac/Linux)
source venv/bin/activate

# Instalar dependências
pip install -r requirements.txt

# Iniciar servidor
python start.py
```

---

**Se nada funcionar, verifique os logs acima ou tente o `test_chat.py` para diagnosticar** 🔍
