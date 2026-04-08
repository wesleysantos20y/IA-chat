from chat.engine import ChatIA
from chat.prompts import listar_prompts, obter_prompt, exibir_prompts_disponiveis
from utils import (
    validar_entrada, sanitizar_entrada, exibir_menu,
    exibir_info_sessao, criar_pasta_dados
)

# ==================================
# Chat IA com OpenAI API
# ==================================


def menu_prompts(ia: ChatIA) -> None:
    """Menu para alterar prompts"""
    exibir_prompts_disponiveis()
    
    try:
        escolha = input("Escolha o número do prompt: ").strip()
        prompts = listar_prompts()
        
        if escolha.isdigit() and 0 < int(escolha) <= len(prompts):
            nome_prompt = prompts[int(escolha) - 1]
            prompt_selecionado = obter_prompt(nome_prompt)
            ia.definir_system_prompt(prompt_selecionado)
            print(f"✅ Prompt alterado para: {nome_prompt}\n")
        else:
            print("❌ Opção inválida!\n")
    except Exception as e:
        print(f"❌ Erro: {e}\n")


def ver_historico(ia: ChatIA) -> None:
    """Exibe o histórico de conversa"""
    historico = ia.obter_historico()
    
    if not historico:
        print("📭 Nenhuma mensagem no histórico.\n")
        return
    
    print("\n" + "="*50)
    print("📜 HISTÓRICO DE CONVERSA")
    print("="*50)
    1
    for i, msg in enumerate(historico, 1):
        role = "👤 Você" if msg["role"] == "user" else "🤖 IA"
        print(f"\n{i}. {role}:")
        print(f"   {msg['content'][:100]}..." if len(msg['content']) > 100 else f"   {msg['content']}")
    
    print("\n" + "="*50 + "\n")


def chat_principal(ia: ChatIA) -> None:
    """Loop principal do chat"""
    print("🤖 Chat IA iniciado (digite 'exit' para sair)\n")
    
    while True:
        try:
            usuario_input = input("Você: ").strip()
            
            if not usuario_input:
                print("⚠️  Digite algo antes de enviar!\n")
                continue
            
            if usuario_input.lower() == "exit":
                print("👋 Encerrando chat...")
                break
            
            if usuario_input.lower() == "prompts":
                menu_prompts(ia)
                continue
            
            if usuario_input.lower() == "historico":
                ver_historico(ia)
                continue
            
            if usuario_input.lower() == "limpar":
                ia.limpar_historico()
                continue
            
            if usuario_input.lower() == "info":
                info = ia.obter_info_memoria()
                print(f"\n📊 Memória: {info['mensagens_armazenadas']}/{info['capacidade_maxima']}")
                print(f"Espaço restante: {info['espaco_restante']}\n")
                continue
            
            # Enviar mensagem
            print("\n⏳ Processando...\n")
            resposta = ia.enviar_mensagem(usuario_input)
            
            if resposta:
                print(f"IA: {resposta}\n")
            else:
                print("❌ Erro ao processar mensagem.\n")
        
        except KeyboardInterrupt:
            print("\n\n👋 Interrompido pelo usuário. Até logo!")
            break
        except Exception as e:
            print(f"❌ Erro inesperado: {e}\n")


def main() -> None:
    """Função principal"""
    exibir_info_sessao()
    criar_pasta_dados()
    
    try:
        # Inicializar IA
        print("🚀 Iniciando ChatIA...")
        ia = ChatIA()
        print("✅ ChatIA iniciado com sucesso!\n")
        
        # Menu principal
        while True:
            opcao = exibir_menu()
            
            if opcao == "1":
                chat_principal(ia)
            elif opcao == "2":
                ver_historico(ia)
            elif opcao == "3":
                ia.limpar_historico()
            elif opcao == "4":
                print("👋 Até logo!")
                break
            else:
                print("❌ Opção inválida! Tente novamente.\n")
    
    except ValueError as e:
        print(f"❌ Erro de configuração: {e}")
        print("ℹ️  Verifique seu arquivo .env")
    except Exception as e:
        print(f"❌ Erro fatal: {e}")


if __name__ == "__main__":
    main()