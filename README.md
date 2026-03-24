# Sistema de Q&A com PDF usando LLMs

## 🎓 Contexto Educacional

Este projeto faz parte do **Curso de Formação em IA** oferecido pelo **Instituto ECOA PUC-Rio** em parceria com o **Serratec**.

O curso aborda conceitos fundamentais sobre Inteligência Artificial e aplicações práticas de Modelos de Linguagem de Grande Escala (Large Language Models - LLMs), explorando ferramentas modernas como LangChain e LangGraph para criar soluções de IA.

---

## 📋 Descrição do Projeto

Sistema inteligente de perguntas e respostas que **carrega documentos PDF**, **extrai automaticamente o conteúdo** e utiliza um **Modelo de Linguagem Grande (LLM)** para responder perguntas relacionadas ao documento com base no contexto extraído.

### Funcionalidades Principais:

✅ Carregamento automático de arquivos PDF  
✅ Extração inteligente de texto de múltiplas páginas  
✅ Processamento de perguntas em linguagem natural  
✅ Respostas contextualizadas baseadas no documento  
✅ Workflow automatizado com LangGraph  
✅ Integração com LLMs via OpenAI/OpenRouter

---

## 🛠️ Tecnologias Utilizadas

| Tecnologia        | Descrição                                        |
| ----------------- | ------------------------------------------------ |
| **Python 3.8+**   | Linguagem de programação                         |
| **LangChain**     | Framework para construir aplicações com LLMs     |
| **LangGraph**     | Biblioteca para criar workflows de processamento |
| **PyPDF**         | Extração de texto de arquivos PDF                |
| **OpenAI API**    | Acesso aos modelos GPT                           |
| **python-dotenv** | Gerenciamento de variáveis de ambiente           |

---

## 📦 Pré-requisitos

- Python 3.8 ou superior
- Chave de API da OpenAI ou OpenRouter
- pip (gerenciador de pacotes Python)

---

## 🚀 Instalação

### 1. Clone ou baixe o projeto:

```bash
git clone https://github.com/Diogooliveira10/pdf-qa-llm-system
cd pdf-qa-llm-system
```

### 2. Crie um ambiente virtual (recomendado):

```bash
# Windows
python -m venv venv
venv\Scripts\activate

# macOS/Linux
python3 -m venv venv
source venv/bin/activate
```

### 3. Instale as dependências:

```bash
pip install -qU langchain langchain_openai langgraph pypdf python-dotenv
```

Ou usando o arquivo `requirements.txt` (se disponível):

```bash
pip install -r requirements.txt
```

### 4. Configure as variáveis de ambiente:

Crie um arquivo `.env` na raiz do projeto:

```env
OPENAI_API_KEY=sua-chave-api-aqui
# Opcional (se usar OpenRouter):
OPENROUTER_BASE_URL=https://openrouter.ai/api/v1
```

---

## 📖 Como Usar

### 1. Prepare um documento PDF:

Coloque um arquivo PDF chamado `documento.pdf` no mesmo diretório do projeto.

### 2. Execute a aplicação:

```bash
python main.py
```

### 3. Visualize as respostas:

O script testará automaticamente 3 perguntas sobre o documento:

- "Qual é o principal argumento do documento?"
- "Qual é a importância da lógica de programação?"
- "O que é um algoritmo?"

### Exemplo de Saída:

```
======================================================================
SISTEMA DE PERGUNTAS E RESPOSTAS SOBRE O DOCUMENTO
======================================================================

[Pergunta 1] Qual é o principal argumento do documento?
----------------------------------------------------------------------
[Resposta] O principal argumento do documento é a importância da lógica
de programação e dos conceitos fundamentais relacionados à elaboração de
algoritmos, que são essenciais para a implementação de programas...
```

---

## 💻 Estrutura do Projeto

```
aula-4/
├── main.py                 # Script principal
├── README.md              # Este arquivo
├── documento.pdf          # Arquivo PDF de teste
└── .env                   # Configuração de API (não incluído no git)
```

---

## 🔄 Funcionamento da Aplicação

```
┌─────────────────────┐
│   PDF Loader        │ ← Carrega documento.pdf
└──────────┬──────────┘
           │
           ▼
┌─────────────────────┐
│   Extrator de Texto │ ← Extrai conteúdo
└──────────┬──────────┘
           │
           ▼
┌─────────────────────┐
│   LangGraph State   │ ← Gerencia estado (pergunta, contexto)
└──────────┬──────────┘
           │
           ▼
┌─────────────────────┐
│   PromptTemplate    │ ← Formata prompt com contexto
└──────────┬──────────┘
           │
           ▼
┌─────────────────────┐
│   LLM (ChatGPT)     │ ← Processa e gera resposta
└──────────┬──────────┘
           │
           ▼
┌─────────────────────┐
│   Resposta Final    │ ← Resultado contextualizado
└─────────────────────┘
```

---

## 🎯 Objetivos de Aprendizado

Este projeto demonstra:

1. **Carregamento e Processamento de Dados**: Como extrair informações de arquivos PDF
2. **Engenharia de Prompts**: Construção de templates efetivos para LLMs
3. **Workflows com LangGraph**: Criação de pipelines de processamento estruturados
4. **Integração de APIs**: Uso de serviços de IA em tempo real
5. **Gestão de Estados**: Manutenção de contexto em aplicações de IA

---

## 🔐 Considerações de Segurança

⚠️ **IMPORTANTE**:

- Nunca faça commit do arquivo `.env` contendo suas chaves de API
- Use variáveis de ambiente em produção
- Mantenha suas chaves de API confidenciais
- Considere usar `getpass` para entrada segura de credenciais

---

## 📝 Exemplos de Uso

### Adicionar novas perguntas:

```python
perguntas = [
    "Qual é o principal argumento do documento?",
    "O documento menciona algoritmos?",
    "Quais são as tecnologias citadas?",
]
```

### Usar um arquivo PDF diferente:

```python
loader = PyPDFLoader("seu-arquivo.pdf")
docs = loader.load()
```

### Mudar o modelo LLM:

```python
llm = ChatOpenAI(model="gpt-4", temperature=0.7)
```

---

## 🐛 Troubleshooting

### Erro: "ModuleNotFoundError: No module named 'langchain_community'"

**Solução:**

```bash
pip install langchain-community
```

### Erro: "No module named 'langchain.prompts'"

**Solução:**

```bash
pip install langchain-core
```

### Erro: "OpenAI API key not found"

**Solução:** Verifique se o arquivo `.env` está configurado corretamente com sua chave.

---

## 📚 Referências

- [LangChain Documentation](https://python.langchain.com)
- [LangGraph Documentation](https://langchain-ai.github.io/langgraph/)
- [OpenAI API Docs](https://platform.openai.com/docs)
- [PyPDF Documentation](https://github.com/py-pdf/pypdf)

---

## 👨‍🎓 Instituto e Parceiros

- **Instituto ECOA PUC-Rio**: Centro de excelência em Inteligência Artificial
- **Serratec**: Empresa especializada em transformação digital

---

## 📄 Licença

Este projeto é fornecido como material educacional do curso de Formação em IA.

---

## 💬 Dúvidas e Sugestões

Para dúvidas sobre o projeto, consulte:

- A documentação do LangChain
- A documentação do LangGraph
- Os exemplos fornecidos no curso

---

**Desenvolvido como parte do Curso de Formação em IA - Instituto ECOA PUC-Rio x Serratec**

_Última atualização: Março de 2026_
