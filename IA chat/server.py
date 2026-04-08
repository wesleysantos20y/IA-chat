"""
Servidor Web para Panda IA
Execute: python server.py
"""

import os
import sys
from datetime import datetime
from flask import Flask, request, jsonify
from flask_cors import CORS
from dotenv import load_dotenv

# Carregar variáveis de ambiente
load_dotenv()

# Verificar API key
api_key = os.getenv("OPENAI_API_KEY")
if not api_key or api_key == "sua_chave_aqui":
    print("\n❌ ERRO: OPENAI_API_KEY não configurada!")
    print("   Edite o arquivo .env e adicione sua chave:")
    print("   OPENAI_API_KEY=sk-proj-sua-chave-aqui")
    sys.exit(1)

# Importar IA
try:
    from chat.engine import ChatIA
    from chat.prompts import obter_prompt
except ImportError as e:
    print(f"\n❌ ERRO ao importar módulos: {e}")
    print("   Verifique se os arquivos estão na pasta correta")
    sys.exit(1)

# ============== INICIALIZAÇÃO ==============
app = Flask(__name__)
CORS(app)

# Inicializar IA
try:
    ia = ChatIA()
    print("\n✅ Panda IA inicializado com sucesso!")
except Exception as e:
    print(f"\n❌ ERRO ao inicializar Panda IA: {e}")
    sys.exit(1)

# ============== ROTAS ==============

@app.route('/')
def index():
    """Serve a página HTML"""
    try:
        with open('site ia.html', 'r', encoding='utf-8') as f:
            return f.read()
    except FileNotFoundError:
        return jsonify({"error": "site ia.html não encontrado"}), 404


@app.route('/api/chat', methods=['POST'])
def chat():
    """
    Endpoint para chat
    Recebe: {"message": "texto da mensagem", "session_id": "id"}
    Retorna: {"response": "resposta da IA", "timestamp": "hora"}
    """
    try:
        data = request.json
        message = data.get('message', '').strip()
        session_id = data.get('session_id', 'default')

        if not message:
            return jsonify({"error": "Mensagem vazia"}), 400

        # Enviar para IA
        response = ia.enviar_mensagem(message)

        if response:
            return jsonify({
                "response": response,
                "timestamp": datetime.now().isoformat(),
                "message_count": ia.memoria.obter_tamanho()
            }), 200
        else:
            return jsonify({"error": "Erro ao processar mensagem"}), 500

    except Exception as e:
        print(f"❌ Erro em /api/chat: {e}")
        return jsonify({"error": f"Erro: {str(e)}"}), 500


@app.route('/api/history', methods=['GET'])
def get_history():
    """Retorna o histórico de conversa"""
    try:
        historico = ia.obter_historico()
        return jsonify({
            "history": historico,
            "total": len(historico)
        }), 200
    except Exception as e:
        print(f"❌ Erro em /api/history: {e}")
        return jsonify({"error": str(e)}), 500


@app.route('/api/clear-history', methods=['POST'])
def clear_history():
    """Limpa o histórico"""
    try:
        ia.limpar_historico()
        return jsonify({"message": "Histórico limpo com sucesso"}), 200
    except Exception as e:
        print(f"❌ Erro em /api/clear-history: {e}")
        return jsonify({"error": str(e)}), 500


@app.route('/api/set-prompt', methods=['POST'])
def set_prompt():
    """
    Altera o prompt do sistema
    Recebe: {"prompt_name": "nome_do_prompt"}
    """
    try:
        data = request.json
        prompt_name = data.get('prompt_name', 'assistente')

        prompt_text = obter_prompt(prompt_name)
        if not prompt_text:
            return jsonify({"error": f"Prompt '{prompt_name}' não encontrado"}), 404

        ia.definir_system_prompt(prompt_text)
        return jsonify({
            "message": f"Prompt alterado para: {prompt_name}",
            "prompt": prompt_text
        }), 200

    except Exception as e:
        print(f"❌ Erro em /api/set-prompt: {e}")
        return jsonify({"error": str(e)}), 500


@app.route('/api/stats', methods=['GET'])
def get_stats():
    """Retorna estatísticas da memória"""
    try:
        info = ia.obter_info_memoria()
        return jsonify({
            "stats": info,
            "model": "gpt-3.5-turbo"
        }), 200
    except Exception as e:
        print(f"❌ Erro em /api/stats: {e}")
        return jsonify({"error": str(e)}), 500


@app.route('/api/health', methods=['GET'])
def health():
    """Verifica saúde da API"""
    return jsonify({
        "status": "online",
        "timestamp": datetime.now().isoformat(),
        "panda_ia": "ativo"
    }), 200


# ============== TRATAMENTO DE ERROS ==============

@app.errorhandler(404)
def not_found(error):
    return jsonify({"error": "Endpoint não encontrado"}), 404


@app.errorhandler(500)
def server_error(error):
    print(f"❌ Erro 500: {error}")
    return jsonify({"error": "Erro interno do servidor"}), 500


# ============== MAIN ==============

if __name__ == '__main__':
    print("\n" + "🐼"*25)
    print("🚀 SERVIDOR PANDA IA INICIADO")
    print("🐼"*25)
    print("\n📱 Acesse: http://localhost:5000")
    print("🛑 Pressione Ctrl+C para parar\n")
    print("="*50 + "\n")

    try:
        app.run(
            debug=True,
            host='0.0.0.0',
            port=5000,
            use_reloader=False  # Desabilitar reloader para evitar erros de inicialização dupla
        )
    except KeyboardInterrupt:
        print("\n\n👋 Servidor parado!")
    except Exception as e:
        print(f"\n❌ Erro ao iniciar servidor: {e}")
        sys.exit(1)
