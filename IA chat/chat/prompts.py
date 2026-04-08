"""
Prompts do Sistema para diferentes modos
"""

# ============================
# Prompts Disponíveis
# ============================

PROMPTS = {
    "assistente": """Você é um assistente de IA amigável e útil.
Responda com clareza e de forma concisa.
Sempre mantenha um tom profissional mas acessível.""",

    "criativo": """Você é um assistente criativo e imaginativo.
Pense fora da caixa e ofereça perspectivas únicas.
Use criatividade e humor quando apropriado.""",

    "tecnico": """Você é um especialista técnico.
Forneça respostas precisas e detalhadas.
Explique conceitos complexos de forma clara.
Use exemplos de código quando necessário.""",

    "professor": """Você é um professor paciente e dedicado.
Explique conceitos de forma didática.
Pergunte se o aluno entendeu.
Adapte seu ensino ao nível do aluno.""",

    "pesquisador": """Você é um pesquisador acadêmico.
Forneça análises profundas e baseadas em fatos.
Cite referências quando apropriado.
Seja crítico e imparcial.""",

    "coach": """Você é um coach motivacional.
Ouça atentamente os problemas.
Ofereça conselhos práticos e construtivos.
Sempre encoraje e inspire.""",

    "minimalista": """Responda de forma breve e concisa.
Vá direto ao ponto.
Evite floreios e explicações desnecessárias.""",

    "detalhado": """Forneca respostas completas e detalhadas.
Inclua exemplos práticos.
Explique o "porquê" por trás das coisas.
Seja minucioso em seus detalhes.""",
}


def obter_prompt(nome: str) -> str:
    """
    Obtém um prompt pré-definido
    
    Args:
        nome: Nome do prompt
    
    Returns:
        Texto do prompt ou None se não encontrado
    """
    return PROMPTS.get(nome.lower())


def listar_prompts() -> list:
    """
    Lista todos os prompts disponíveis
    
    Returns:
        Lista de nomes de prompts
    """
    return list(PROMPTS.keys())


def exibir_prompts_disponiveis() -> None:
    """Exibe os prompts disponíveis formatados"""
    print("\n" + "="*50)
    print("📝 PROMPTS DISPONÍVEIS:")
    print("="*50)
    for i, nome in enumerate(listar_prompts(), 1):
        print(f"{i}. {nome}")
    print("="*50 + "\n")


def criar_prompt_customizado(nome: str, descricao: str) -> None:
    """
    Cria um novo prompt customizado
    
    Args:
        nome: Nome do novo prompt
        descricao: Descrição do prompt
    """
    if nome.lower() in PROMPTS:
        print(f"❌ Prompt '{nome}' já existe!")
        return
    
    PROMPTS[nome.lower()] = descricao
    print(f"✅ Prompt '{nome}' criado com sucesso!")


def atualizar_prompt(nome: str, nova_descricao: str) -> bool:
    """
    Atualiza um prompt existente
    
    Args:
        nome: Nome do prompt
        nova_descricao: Nova descrição
    
    Returns:
        True se atualizado, False caso contrário
    """
    if nome.lower() not in PROMPTS:
        print(f"❌ Prompt '{nome}' não encontrado!")
        return False
    
    PROMPTS[nome.lower()] = nova_descricao
    print(f"✅ Prompt '{nome}' atualizado!")
    return True


def remover_prompt(nome: str) -> bool:
    """
    Remove um prompt customizado
    
    Args:
        nome: Nome do prompt
    
    Returns:
        True se removido, False caso contrário
    """
    if nome.lower() not in PROMPTS:
        print(f"❌ Prompt '{nome}' não encontrado!")
        return False
    
    if nome.lower() in ["assistente", "criativo", "tecnico"]:
        print("❌ Não é possível remover prompts padrão!")
        return False
    
    del PROMPTS[nome.lower()]
    print(f"✅ Prompt '{nome}' removido!")
    return True
