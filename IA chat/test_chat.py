"""
Teste do Chat IA
Execute: python test_chat.py
"""

from chat.engine import ChatIA
from chat.prompts import obter_prompt, listar_prompts
from utils import validar_entrada, sanitizar_entrada
from config import MODEL, MEMORY_SIZE
import time


def test_basico():
    """Testa funcionamento básico"""
    print("\n" + "="*50)
    print("✅ TESTE 1: Inicialização")
    print("="*50)
    
    try:
        ia = ChatIA()
        print(f"✓ ChatIA inicializado")
        print(f"✓ Modelo: {MODEL}")
        print(f"✓ Memória: {MEMORY_SIZE} mensagens")
        return True
    except Exception as e:
        print(f"✗ Erro: {e}")
        return False


def test_mensagem_simples():
    """Testa envio de mensagem simples"""
    print("\n" + "="*50)
    print("✅ TESTE 2: Mensagem Simples")
    print("="*50)
    
    try:
        ia = ChatIA()
        print("⏳ Enviando: 'Qual é 2 + 2?'")
        resposta = ia.enviar_mensagem("Qual é 2 + 2?")
        
        if resposta:
            print(f"✓ Resposta recebida: {resposta[:100]}...")
            return True
        else:
            print("✗ Resposta vazia")
            return False
    except Exception as e:
        print(f"✗ Erro: {e}")
        return False


def test_multiplas_mensagens():
    """Testa múltiplas mensagens com contexto"""
    print("\n" + "="*50)
    print("✅ TESTE 3: Múltiplas Mensagens (Contexto)")
    print("="*50)
    
    try:
        ia = ChatIA()
        mensagens = [
            "Meu nome é Wesley",
            "Qual é meu nome?",
            "Qual é meu nome de novo?"
        ]
        
        for msg in mensagens:
            print(f"\n👤 Você: {msg}")
            resposta = ia.enviar_mensagem(msg)
            print(f"🤖 IA: {resposta[:80]}...")
            time.sleep(1)  # Pequeno delay
        
        return True
    except Exception as e:
        print(f"✗ Erro: {e}")
        return False


def test_prompts():
    """Testa diferentes prompts"""
    print("\n" + "="*50)
    print("✅ TESTE 4: Diferentes Prompts")
    print("="*50)
    
    try:
        prompts = listar_prompts()
        print(f"✓ Total de prompts: {len(prompts)}")
        
        for prompt_name in prompts[:3]:  # Testa 3 prompts
            print(f"\n🔄 Testando prompt: {prompt_name}")
            ia = ChatIA()
            prompt_text = obter_prompt(prompt_name)
            ia.definir_system_prompt(prompt_text)
            print(f"✓ Prompt '{prompt_name}' definido")
        
        return True
    except Exception as e:
        print(f"✗ Erro: {e}")
        return False


def test_memoria():
    """Testa gerenciamento de memória"""
    print("\n" + "="*50)
    print("✅ TESTE 5: Memória e Histórico")
    print("="*50)
    
    try:
        ia = ChatIA()
        
        # Adicionar 5 mensagens
        print("🔄 Adicionando 5 mensagens...")
        for i in range(5):
            ia.enviar_mensagem(f"Mensagem teste número {i+1}")
            print(f"  → Mensagem {i+1} enviada")
        
        # Ver histórico
        historico = ia.obter_historico()
        print(f"\n✓ Histórico: {len(historico)} mensagens")
        
        # Ver info
        info = ia.obter_info_memoria()
        print(f"✓ Armazenadas: {info['mensagens_armazenadas']}/{info['capacidade_maxima']}")
        print(f"✓ Espaço disponível: {info['espaco_restante']}")
        
        return True
    except Exception as e:
        print(f"✗ Erro: {e}")
        return False


def test_validacao():
    """Testa funções de validação"""
    print("\n" + "="*50)
    print("✅ TESTE 6: Validação de Entrada")
    print("="*50)
    
    try:
        # Teste validar_entrada
        assert validar_entrada("Olá") == True
        assert validar_entrada("") == False
        assert validar_entrada("   ") == False
        print("✓ validar_entrada() funcionando")
        
        # Teste sanitizar_entrada
        assert sanitizar_entrada("  Olá  ") == "Olá"
        print("✓ sanitizar_entrada() funcionando")
        
        return True
    except Exception as e:
        print(f"✗ Erro: {e}")
        return False


def executar_todos_testes():
    """Executa todos os testes"""
    print("\n" + "🧪 "*25)
    print("SUITE DE TESTES - CHAT IA")
    print("🧪 "*25)
    
    testes = [
        ("Inicialização", test_basico),
        ("Mensagem Simples", test_mensagem_simples),
        ("Múltiplas Mensagens", test_multiplas_mensagens),
        ("Diferentes Prompts", test_prompts),
        ("Memória", test_memoria),
        ("Validação", test_validacao),
    ]
    
    resultados = []
    
    for nome, teste_func in testes:
        try:
            resultado = teste_func()
            resultados.append((nome, resultado))
        except KeyboardInterrupt:
            print("\n\n⚠️ Testes interrompidos pelo usuário")
            break
        except Exception as e:
            print(f"\n⚠️ Erro inesperado em {nome}: {e}")
            resultados.append((nome, False))
    
    # Resumo
    print("\n" + "="*50)
    print("📊 RESUMO DOS TESTES")
    print("="*50)
    
    successo = sum(1 for _, resultado in resultados if resultado)
    total = len(resultados)
    
    for nome, resultado in resultados:
        status = "✅ PASSOU" if resultado else "❌ FALHOU"
        print(f"{status}: {nome}")
    
    print("="*50)
    print(f"Resultado: {successo}/{total} testes passaram")
    
    if successo == total:
        print("🎉 TODOS OS TESTES PASSARAM!")
    else:
        print(f"⚠️ {total - successo} teste(s) falharam")
    
    print("="*50 + "\n")


if __name__ == "__main__":
    executar_todos_testes()
