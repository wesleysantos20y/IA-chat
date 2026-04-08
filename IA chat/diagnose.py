"""
Diagnóstico do Panda IA
Execute: python diagnose.py
"""

import os
from pathlib import Path

def print_header(title):
    print(f"\n{'='*60}")
    print(f"🔍 {title}")
    print(f"{'='*60}\n")


def test_env():
    """Testa configuração do .env"""
    print_header("1. Testando .env")
    
    if not os.path.exists('.env'):
        print("❌ Arquivo .env não encontrado!")
        return False
    
    print("✅ Arquivo .env encontrado")
    
    with open('.env', 'r') as f:
        content = f.read()
    
    if 'OPENAI_API_KEY' not in content:
        print("❌ OPENAI_API_KEY não configurada no .env")
        return False
    
    if 'sua_chave_aqui' in content:
        print("❌ OPENAI_API_KEY é um placeholder!")
        print("   Edite .env e adicione sua chave real")
        return False
    
    if 'sk-proj-' not in content:
        print("⚠️  OPENAI_API_KEY não parece uma chave válida")
        return False
    
    print("✅ OPENAI_API_KEY está configurada")
    return True


def test_imports():
    """Testa importação de módulos"""
    print_header("2. Testando Imports")
    
    modules = {
        'flask': 'Flask',
        'flask_cors': 'Flask-CORS',
        'openai': 'OpenAI',
        'dotenv': 'python-dotenv'
    }
    
    all_ok = True
    for module, name in modules.items():
        try:
            __import__(module)
            print(f"✅ {name}")
        except ImportError:
            print(f"❌ {name} - NÃO INSTALADO")
            all_ok = False
    
    return all_ok


def test_files():
    """Testa se arquivos necessários existem"""
    print_header("3. Testando Arquivos")
    
    files = [
        'site ia.html',
        'server.py',
        'config.py',
        'chat/engine.py',
        'chat/memory.py',
        'chat/prompts.py',
        'utils/helpers.py'
    ]
    
    all_ok = True
    for file in files:
        if os.path.exists(file):
            print(f"✅ {file}")
        else:
            print(f"❌ {file} - NÃO ENCONTRADO")
            all_ok = False
    
    return all_ok


def test_panda_ia():
    """Testa inicialização do Panda IA"""
    print_header("4. Testando Panda IA")
    
    try:
        from dotenv import load_dotenv
        load_dotenv()
        print("✅ .env carregado")
    except Exception as e:
        print(f"❌ Erro ao carregar .env: {e}")
        return False
    
    try:
        from chat.engine import ChatIA
        print("✅ ChatIA importado")
    except Exception as e:
        print(f"❌ Erro ao importar ChatIA: {e}")
        return False
    
    try:
        ia = ChatIA()
        print("✅ Panda IA inicializado")
    except Exception as e:
        print(f"❌ Erro ao inicializar Panda IA: {e}")
        print(f"   Isso geralmente significa que a chave OpenAI está inválida")
        return False
    
    try:
        # Teste uma mensagem simples
        response = ia.enviar_mensagem("Teste")
        if response:
            print("✅ Panda IA respondeu com sucesso!")
            return True
        else:
            print("❌ Panda IA não conseguiu responder")
            return False
    except Exception as e:
        print(f"❌ Erro ao testar resposta: {e}")
        return False


def test_flask():
    """Testa Flask"""
    print_header("5. Testando Flask")
    
    try:
        from flask import Flask
        app = Flask(__name__)
        print("✅ Flask inicializado")
        return True
    except Exception as e:
        print(f"❌ Erro com Flask: {e}")
        return False


def test_port():
    """Testa se porta 5000 está disponível"""
    print_header("6. Testando Porta 5000")
    
    import socket
    
    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    result = sock.connect_ex(('127.0.0.1', 5000))
    sock.close()
    
    if result == 0:
        print("⚠️  Porta 5000 já está em uso!")
        print("   Algo já está rodando na porta 5000")
        print("   Opções:")
        print("   1. Matar o processo: taskkill /PID <PID> /F")
        print("   2. Usar outra porta: editar server.py")
        return False
    else:
        print("✅ Porta 5000 está disponível")
        return True


def print_results(results):
    """Imprime resumo dos testes"""
    print_header("📊 RESUMO")
    
    for test_name, passed in results.items():
        status = "✅ PASSOU" if passed else "❌ FALHOU"
        print(f"{status}: {test_name}")
    
    total = len(results)
    passed = sum(1 for v in results.values() if v)
    
    print(f"\nResultado: {passed}/{total} testes passaram")
    
    if passed == total:
        print("\n🎉 Tudo está OK! Execute: python start.py")
    else:
        print("\n⚠️  Existem problemas a resolver")


def main():
    print("\n" + "🐼"*30)
    print("PANDA IA - DIAGNÓSTICO")
    print("🐼"*30)
    
    results = {
        "Arquivo .env": test_env(),
        "Imports": test_imports(),
        "Arquivos": test_files(),
        "Porta 5000": test_port(),
        "Flask": test_flask(),
    }
    
    # Só testa Panda IA se os testes anteriores passaram
    if all(v for k, v in results.items() if k != "Panda IA"):
        results["Panda IA"] = test_panda_ia()
    else:
        print_header("5. Testando Panda IA")
        print("⏭️  Pulado (falhas anteriores)")
        results["Panda IA"] = None
    
    print_results({k: v for k, v in results.items() if v is not None})
    
    print("\n" + "="*60)
    print("Para mais detalhes, veja START.md")
    print("="*60 + "\n")


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\nInterrompido!")
    except Exception as e:
        print(f"\n❌ Erro no diagnóstico: {e}")
        import traceback
        traceback.print_exc()
