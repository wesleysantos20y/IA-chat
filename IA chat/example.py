"""
Exemplo de uso avançado do Chat IA
Execute: python example.py
"""

from chat.engine import ChatIA
from chat.prompts import obter_prompt, listar_prompts
from utils import salvar_historico, carregar_historico
import json


def exemplo_basico():
    """Exemplo básico de uso"""
    print("\n" + "="*50)
    print("📍 EXEMPLO 1: USO BÁSICO")
    print("="*50)
    
    # Inicializar IA
    ia = ChatIA()
    
    # Fazer uma pergunta simples
    resposta = ia.enviar_mensagem("Qual é a capital da França?")
    print(f"Resposta: {resposta}\n")


def exemplo_multiplas_mensagens():
    """Exemplo com múltiplas mensagens"""
    print("\n" + "="*50)
    print("📍 EXEMPLO 2: MÚLTIPLAS MENSAGENS")
    print("="*50)
    
    ia = ChatIA()
    perguntas = [
        "Qual é a maior montanha do mundo?",
        "Qual é sua altura em metros?",
        "Ela fica em qual país?"
    ]
    
    for pergunta in perguntas:
        resposta = ia.enviar_mensagem(pergunta)
        print(f"P: {pergunta}")
        print(f"R: {resposta}\n")


def exemplo_prompts_diferentes():
    """Exemplo usando diferentes prompts"""
    print("\n" + "="*50)
    print("📍 EXEMPLO 3: PROMPTS DIFERENTES")
    print("="*50)
    
    pergunta = "Explique o conceito de programação orientada a objetos"
    
    # Teste com prompt técnico
    ia = ChatIA()
    prompt_tecnico = obter_prompt("tecnico")
    ia.definir_system_prompt(prompt_tecnico)
    
    resposta_tecnica = ia.enviar_mensagem(pergunta)
    print(f"Modo TÉCNICO:")
    print(f"{resposta_tecnica[:200]}...\n")
    
    # Teste com prompt didático
    ia2 = ChatIA()
    prompt_professor = obter_prompt("professor")
    ia2.definir_system_prompt(prompt_professor)
    
    resposta_didatica = ia2.enviar_mensagem(pergunta)
    print(f"Modo PROFESSOR:")
    print(f"{resposta_didatica[:200]}...\n")


def exemplo_historico():
    """Exemplo com histórico de conversa"""
    print("\n" + "="*50)
    print("📍 EXEMPLO 4: HISTÓRICO DE CONVERSA")
    print("="*50)
    
    ia = ChatIA()
    
    # Conversa com contexto
    ia.enviar_mensagem("Meu nome é Wesley")
    ia.enviar_mensagem("Qual é meu nome?")
    
    # Ver histórico
    historico = ia.obter_historico()
    print(f"Total de mensagens: {len(historico)}\n")
    
    for msg in historico:
        print(f"{msg['role'].upper()}: {msg['content']}\n")


def exemplo_salvar_carregar():
    """Exemplo de salvar e carregar histórico"""
    print("\n" + "="*50)
    print("📍 EXEMPLO 5: SALVAR E CARREGAR HISTÓRICO")
    print("="*50)
    
    ia = ChatIA()
    
    # Criar histórico
    ia.enviar_mensagem("Olá! Como vai?")
    ia.enviar_mensagem("Qual é a data de hoje?")
    
    # Salvar histórico
    historico = ia.obter_historico()
    salvar_historico(historico, "exemplo_historico.json")
    print("✅ Histórico salvo em 'exemplo_historico.json'\n")
    
    # Carregar histórico
    historico_carregado = carregar_historico("exemplo_historico.json")
    print(f"✅ Histórico carregado: {len(historico_carregado)} mensagens\n")


def exemplo_info_memoria():
    """Exemplo de informações de memória"""
    print("\n" + "="*50)
    print("📍 EXEMPLO 6: INFORMAÇÕES DE MEMÓRIA")
    print("="*50)
    
    ia = ChatIA()
    
    # Adicionar algumas mensagens
    for i in range(3):
        ia.enviar_mensagem(f"Pergunta número {i+1}")
    
    # Obter info
    info = ia.obter_info_memoria()
    print(f"Mensagens armazenadas: {info['mensagens_armazenadas']}")
    print(f"Capacidade máxima: {info['capacidade_maxima']}")
    print(f"Espaço restante: {info['espaco_restante']}\n")


def exemplo_listar_prompts():
    """Exemplo de listar prompts disponíveis"""
    print("\n" + "="*50)
    print("📍 EXEMPLO 7: PROMPTS DISPONÍVEIS")
    print("="*50)
    
    prompts = listar_prompts()
    print(f"Total de prompts: {len(prompts)}\n")
    
    for prompt in prompts:
        print(f"- {prompt}")
    print()


def executar_todos_exemplos():
    """Executa todos os exemplos"""
    print("\n" + "🚀"*25)
    print("EXEMPLOS DE USO DO CHAT IA")
    print("🚀"*25 + "\n")
    
    try:
        exemplo_basico()
        exemplo_multiplas_mensagens()
        exemplo_listar_prompts()
        exemplo_prompts_diferentes()
        exemplo_historico()
        exemplo_salvar_carregar()
        exemplo_info_memoria()
        
        print("\n" + "✅"*25)
        print("TODOS OS EXEMPLOS EXECUTADOS COM SUCESSO!")
        print("✅"*25 + "\n")
    
    except Exception as e:
        print(f"\n❌ Erro ao executar exemplos: {e}\n")


if __name__ == "__main__":
    # Execute os exemplos que desejar:
    # exemplo_basico()
    # exemplo_multiplas_mensagens()
    # exemplo_prompts_diferentes()
    # exemplo_historico()
    # exemplo_salvar_carregar()
    # exemplo_info_memoria()
    # exemplo_listar_prompts()
    
    # Ou execute todos:
    executar_todos_exemplos()
