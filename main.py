import os
import getpass

from langchain_community.document_loaders import PyPDFLoader
from langchain_openai import ChatOpenAI
from langchain_core.prompts import PromptTemplate
from langgraph.graph import StateGraph
from dotenv import load_dotenv

# Carregar variáveis de ambiente
load_dotenv()

# Verificar se a chave de API está disponível
if not os.environ.get("OPENAI_API_KEY"):
    os.environ["OPENAI_API_KEY"] = getpass.getpass("Enter API key for OpenAI: ")

class State(dict):
    """Define a estrutura de dados que será passada pela cadeia de processamento"""
    pergunta: str
    contexto: list
    resposta: str

def generate(state: State):
    """
    Nó que processa a pergunta com o contexto extraído do PDF
    
    Args:
        state: Dicionário com 'pergunta' e 'contexto' (lista de documentos)
        
    Returns:
        Dicionário com 'resposta' gerada pelo LLM
    """
    # Concatenar todo o conteúdo das páginas em uma única string
    docs_content = "\n\n".join(doc.page_content for doc in state["contexto"])
    
    # Invocar a cadeia (prompt + LLM)
    response = qna_chain.invoke({
        "pergunta": state["pergunta"], 
        "contexto": docs_content
    })
    
    return {"resposta": response.content}

template = """
Você é um assistente especializado em responder perguntas sobre documentos.

Responda à pergunta abaixo baseando-se exclusivamente no contexto fornecido.
Se a pergunta não puder ser respondida com o contexto disponível, responda claramente "Não sei".

CONTEXTO DO DOCUMENTO:
{contexto}

PERGUNTA:
{pergunta}

RESPOSTA:
"""

prompt = PromptTemplate(
    template=template,
    input_variables=["pergunta", "contexto"],
)

llm = ChatOpenAI(
    model="gpt-4o-mini", 
    base_url=os.environ.get("OPENROUTER_BASE_URL")
)

# Criar a cadeia: prompt → LLM
qna_chain = prompt | llm

graph_builder = StateGraph(State)

# Adicionar o nó de processamento
graph_builder.add_node("generate", generate)

# Definir entrada e saída do grafo
graph_builder.set_entry_point("generate")
graph_builder.set_finish_point("generate")

# Compilar o grafo
app = graph_builder.compile()

print("📄 Carregando PDF...")
loader = PyPDFLoader("documento.pdf")
docs = loader.load()
print(f"✅ PDF carregado com sucesso! ({len(docs)} página(s))")

print("\n" + "="*70)
print("SISTEMA DE PERGUNTAS E RESPOSTAS SOBRE O DOCUMENTO")
print("="*70)

# Lista de perguntas de teste
perguntas = [
    "Qual é o principal argumento do documento?",
    "Qual é a importância da lógica de programação?",
    "O que é um algoritmo?"
]

# Processar cada pergunta
for i, pergunta in enumerate(perguntas, 1):
    print(f"\n[Pergunta {i}] {pergunta}")
    print("-" * 70)
    
    # Invocar o grafo com a pergunta e o contexto
    response = app.invoke({
        "contexto": docs,
        "pergunta": pergunta
    })
    
    print(f"[Resposta] {response['resposta']}")
    print()

"""
Aplicação de Q&A com PDF usando LangChain e LangGraph

Esta aplicação demonstra como:
1. Carregar um documento PDF
2. Extrair todo o seu conteúdo textual
3. Usar LangGraph para criar um workflow de perguntas e respostas
4. Integrar um LLM para responder perguntas baseadas no contexto do PDF
"""
