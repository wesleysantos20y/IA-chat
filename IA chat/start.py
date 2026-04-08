"""
Start Chat IA Server - Com verificação de dependências
Execute: python start.py
"""

import sys
import os
import subprocess

def check_requirements():
    """Verifica se todas as dependências estão instaladas"""
    print("\n🔍 Verificando dependências...\n")
    
    required = {
        'flask': 'Flask',
        'flask_cors': 'Flask-CORS',
        'openai': 'OpenAI',
        'dotenv': 'python-dotenv'
    }
    
    missing = []
    
    for package, name in required.items():
        try:
            __import__(package)
            print(f"✅ {name:<20} OK")
        except ImportError:
            print(f"❌ {name:<20} FALTANDO")
            missing.append(package)
    
    if missing:
        print("\n⚠️  Dependências faltando! Instalando...\n")
        for package in missing:
            subprocess.check_call([sys.executable, "-m", "pip", "install", package])
        print("\n✅ Dependências instaladas!")
    else:
        print("\n✅ Todas as dependências estão instaladas!")
    
    return len(missing) == 0


def check_files():
    """Verifica se os arquivos necessários existem"""
    print("\n📁 Verificando arquivos...\n")
    
    files_needed = [
        'site ia.html',
        'server.py',
        'config.py',
        '.env',
        'chat/engine.py',
        'chat/memory.py',
        'chat/prompts.py',
        'utils/helpers.py'
    ]
    
    missing = []
    
    for file in files_needed:
        if os.path.exists(file):
            print(f"✅ {file:<30} OK")
        else:
            print(f"❌ {file:<30} FALTANDO")
            missing.append(file)
    
    if missing:
        print(f"\n⚠️  {len(missing)} arquivo(s) faltando!")
        return False
    else:
        print("\n✅ Todos os arquivos encontrados!")
        return True


def check_env():
    """Verifica arquivo .env"""
    print("\n🔐 Verificando .env...\n")
    
    if not os.path.exists('.env'):
        print("❌ Arquivo .env não encontrado!")
        return False
    
    with open('.env', 'r') as f:
        content = f.read()
    
    if 'OPENAI_API_KEY' not in content:
        print("❌ OPENAI_API_KEY não configurada!")
        return False
    
    if 'sua_chave_aqui' in content or 'sk-proj-' not in content:
        print("⚠️  OPENAI_API_KEY ainda é um placeholder!")
        print("   Edite .env e adicione sua chave real")
        return False
    
    print("✅ .env configurado corretamente!")
    return True


def start_server():
    """Inicia o servidor Flask"""
    print("\n" + "="*50)
    print("🚀 INICIANDO SERVIDOR...")
    print("="*50)
    print("\n📱 Acesse: http://localhost:5000")
    print("🛑 Pressione Ctrl+C para parar\n")
    print("="*50 + "\n")
    
    try:
        os.system("python server.py")
    except KeyboardInterrupt:
        print("\n\n👋 Servidor parado!")


def main():
    print("\n" + "🐼"*25)
    print("PANDA IA - STARTUP")
    print("🐼"*25)
    
    # Verificar dependências
    if not check_requirements():
        print("\n❌ Erro ao instalar dependências")
        return False
    
    # Verificar arquivos
    if not check_files():
        print("\n❌ Arquivos necessários não encontrados")
        return False
    
    # Verificar .env
    if not check_env():
        print("\n⚠️  Configure o .env corretamente antes de iniciar")
        return False
    
    # Iniciar servidor
    start_server()
    return True


if __name__ == "__main__":
    try:
        success = main()
        sys.exit(0 if success else 1)
    except KeyboardInterrupt:
        print("\n\n👋 Interrompido!")
        sys.exit(0)
    except Exception as e:
        print(f"\n❌ Erro: {e}")
        sys.exit(1)
