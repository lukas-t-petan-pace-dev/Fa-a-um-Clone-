"""
Nova IA - Agente de IA para responder perguntas
"""

from framework import Agent, DeterministicReasoning


def buscar_informacao(query: str) -> str:
    """Busca informações sobre diversos temas"""
    base_conhecimento = {
        "python": "Python é uma linguagem de programação de alto nível, interpretada e multiparadigma. Criada por Guido van Rossum em 1991, é conhecida por sua sintaxe simples e legibilidade.",
        "java": "Java é uma linguagem de programação orientada a objetos desenvolvida pela Sun Microsystems. Seu princípio é 'Write Once, Run Anywhere' (Escreva uma vez, execute em qualquer lugar).",
        "javascript": "JavaScript é uma linguagem de programação interpretada, usada principalmente para desenvolvimento web front-end, mas também serve para back-end com Node.js.",
        "html": "HTML (HyperText Markup Language) é a linguagem de marcação padrão para criar páginas web.",
        "css": "CSS (Cascading Style Sheets) é uma linguagem de estilo usada para definir a aparência de documentos HTML.",
        "github": "GitHub é uma plataforma de hospedagem de código-fonte e arquivos com controle de versão usando o Git.",
        "git": "Git é um sistema de controle de versão distribuído, usado para rastrear alterações no código-fonte durante o desenvolvimento de software.",
        "api": "API (Application Programming Interface) é um conjunto de regras e protocolos que permite que diferentes software se comuniquem entre si.",
        "database": "Database (Banco de dados) é uma coleção organizada de informações, ou dados, geralmente armazenados eletronicamente em um sistema de computador.",
        "sql": "SQL (Structured Query Language) é uma linguagem padrão para gerenciar e manipular bancos de dados relacionais.",
        "machine learning": "Machine Learning (Aprendizado de Máquina) é um subcampo da IA que permite aos sistemas aprender e melhorar automaticamente a partir da experiência.",
        "inteligencia artificial": "Inteligência Artificial (IA) é o campo da ciência da computação focado em criar sistemas capazes de realizar tarefas que normalmente requerem inteligência humana.",
        "ia": "Inteligência Artificial (IA) é o campo da ciência da computação focado em criar sistemas capazes de realizar tarefas que normalmente requerem inteligência humana.",
        "deep learning": "Deep Learning (Aprendizado Profundo) é um subcampo do machine learning que usa redes neurais artificiais com múltiplas camadas.",
        "neural network": "Rede Neural Artificial é um modelo computacional inspirado no funcionamento do cérebro humano, composto por neurônios artificiais conectados.",
        "framework": "Framework é uma estrutura de software que fornece uma base genérica que pode ser estendida por desenvolvedores.",
        "docker": "Docker é uma plataforma para desenvolver, enviar e executar aplicações em containers.",
        "kubernetes": "Kubernetes (K8s) é uma plataforma de orquestração de containers de código aberto.",
        "cloud": "Cloud Computing (Computação em Nuvem) é a entrega de serviços de computação pela internet.",
        "aws": "Amazon Web Services (AWS) é uma plataforma de serviços de computação em nuvem oferecida pela Amazon.",
    }
    
    query_lower = query.lower()
    for chave, valor in base_conhecimento.items():
        if chave in query_lower:
            return valor
    
    return "Desculpe, não tenho informação sobre esse tema em minha base de conhecimento."


def tradutor(texto: str, idioma: str = "ingles") -> str:
    """Traduz texto para diferentes idiomas"""
    traducoes = {
        "ola": {"ingles": "Hello", "espanhol": "Hola", "frances": "Bonjour", "alemao": "Hallo", "italiano": "Ciao"},
        "hello": {"portugues": "Olá", "espanhol": "Hola", "frances": "Bonjour", "alemao": "Hallo"},
        "goodbye": {"portugues": "Adeus", "ingles": "Goodbye", "espanhol": "Adios", "frances": "Au revoir"},
        "obrigado": {"ingles": "Thank you", "espanhol": "Gracias", "frances": "Merci", "alemao": "Danke"},
        "thank you": {"portugues": "Obrigado", "espanhol": "Gracias", "frances": "Merci", "alemao": "Danke"},
        "sim": {"ingles": "Yes", "espanhol": "Si", "frances": "Oui", "alemao": "Ja"},
        "nao": {"ingles": "No", "espanhol": "No", "frances": "Non", "alemao": "Nein"},
        "bom dia": {"ingles": "Good morning", "espanhol": "Buenos días", "frances": "Bonjour", "alemao": "Guten Morgen"},
        "boa noite": {"ingles": "Good night", "espanhol": "Buenas noches", "frances": "Bonne nuit", "alemao": "Gute Nacht"},
    }
    
    texto_lower = texto.lower()
    idioma_lower = idioma.lower()
    
    if texto_lower in traducoes:
        if idioma_lower in traducoes[texto_lower]:
            return traducoes[texto_lower][idioma_lower]
    
    return f"Tradução de '{texto}' para {idioma} não disponível."


def calcular(operacao: str, a: float, b: float) -> str:
    """Calculadora matemática"""
    operacoes = {
        "somar": lambda x, y: x + y,
        "soma": lambda x, y: x + y,
        "add": lambda x, y: x + y,
        "subtrair": lambda x, y: x - y,
        "subtracao": lambda x, y: x - y,
        "subtract": lambda x, y: x - y,
        "multiplicar": lambda x, y: x * y,
        "multiplicacao": lambda x, y: x * y,
        "multiply": lambda x, y: x * y,
        "dividir": lambda x, y: x / y if y != 0 else "Erro: divisão por zero",
        "divisao": lambda x, y: x / y if y != 0 else "Erro: divisão por zero",
        "divide": lambda x, y: x / y if y != 0 else "Erro: divisão por zero",
        "potencia": lambda x, y: x ** y,
        "potency": lambda x, y: x ** y,
        "raiz": lambda x, y: x ** (1/y),
        "root": lambda x, y: x ** (1/y),
    }
    
    op_lower = operacao.lower()
    if op_lower in operacoes:
        resultado = operacoes[op_lower](a, b)
        return f"Resultado: {resultado}"
    
    return f"Operação '{operacao}' não suportada. Use: somar, subtrair, multiplicar, dividir, potencia, raiz"


def get_horario() -> str:
    """Retorna o horário atual"""
    from datetime import datetime
    agora = datetime.now()
    return agora.strftime("%H:%M:%S")


def get_data() -> str:
    """Retorna a data atual"""
    from datetime import datetime
    agora = datetime.now()
    return agora.strftime("%d/%m/%Y")


def get_clima(cidade: str) -> str:
    """Retorna o clima de uma cidade (dado simulado)"""
    climas = {
        "sao paulo": "São Paulo: Ensolarado, 25°C",
        "são paulo": "São Paulo: Ensolarado, 25°C",
        "rio de janeiro": "Rio de Janeiro: Parcialmente nublado, 28°C",
        "brasilia": "Brasília: Seco, 30°C",
        "curitiba": "Curitiba: Nublado, 18°C",
        "salvador": "Salvador: Chuvoso, 26°C",
        "recife": "Recife: Chuvoso, 27°C",
        "belo horizonte": "Belo Horizonte: Ensolarado, 24°C",
    }
    
    cidade_lower = cidade.lower()
    return climas.get(cidade_lower, f"Clima para {cidade} não disponível.")


# Criar o agente Nova IA
agent = Agent(
    name="Nova IA",
    goal="Responder perguntas dos usuários sobre diversos temas, traduzir textos, calcular operações matemáticas e fornecer informações úteis",
    reasoning=DeterministicReasoning(),
    use_tokens=False,
    verbose=True
)

# Adicionar ferramentas
agent.add_tool(buscar_informacao)
agent.add_tool(tradutor)
agent.add_tool(calcular)
agent.add_tool(get_horario)
agent.add_tool(get_data)
agent.add_tool(get_clima)


#Modo interativo
if __name__ == "__main__":
    print("\n" + "="*50)
    print("🤖 Nova IA - Assistente Virtual")
    print("="*50)
    print("\nPosso ajudar você com:")
    print("  • Responder perguntas sobre tecnologia")
    print("  • Traduzir textos para outros idiomas")
    print("  • Fazer cálculos matemáticos")
    print("  • Informar horário e data")
    print("  • Consultar clima de cidades")
    print("\nDigite 'sair' para encerrar\n")
    
    agent.chat()
