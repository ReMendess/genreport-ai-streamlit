# GenReport Simplify AI

<p align="center">
  <a href="https://www.fiap.com.br/"><img src="assets/logo-fiap.png" alt="FIAP" width="35%"></a>
</p>

<p align="center">
  <strong>Enterprise Challenge · Sprint 1 · Dasa / Genera</strong>
</p>

---

Aplicação de **interpretação inteligente de relatórios genéticos** que transforma PDFs técnicos em uma experiência conversacional, clara e orientada à prevenção — utilizando **RAG** (Retrieval-Augmented Generation), busca semântica e IA generativa local via **Ollama**.

## Índice

- [Sobre o projeto](#sobre-o-projeto)
- [Problema de negócio](#problema-de-negócio)
- [Como funciona](#como-funciona)
- [Arquitetura](#arquitetura)
- [Tecnologias](#tecnologias)
- [Estrutura do repositório](#estrutura-do-repositório)
- [Pré-requisitos](#pré-requisitos)
- [Instalação e execução](#instalação-e-execução)
- [Interface web (Streamlit)](#interface-web-streamlit)
- [Modo terminal (CLI)](#modo-terminal-cli)
- [Governança e privacidade](#governança-e-privacidade)
- [Equipe](#equipe)
- [Próximos passos](#próximos-passos)

---

## Sobre o projeto

O **GenReport Simplify AI** foi desenvolvido no contexto do **Enterprise Challenge FIAP × Dasa**, para o produto **Genera**: exames genéticos que entregam informações valiosas sobre predisposições, metabolismo, saúde e muito mais.

O desafio central é que relatórios genéticos costumam ser:

- Extensos e em **linguagem técnica**
- Entregues em **PDF estático**, com pouca interatividade
- Difíceis de interpretar pelo **paciente** sem apoio profissional

Nossa solução permite que o usuário **converse com o próprio relatório**: faz perguntas em linguagem natural e recebe respostas baseadas exclusivamente no conteúdo do documento, com tom acessível e foco em prevenção.

### O que a aplicação faz hoje

| Funcionalidade | Descrição |
|----------------|-----------|
| Leitura automática do PDF | Carrega o relatório de `data/raw/` sem upload manual |
| Extração e limpeza de texto | PyMuPDF + normalização para indexação |
| Base vetorial persistida | ChromaDB com cache — reindexa só se o PDF mudar |
| Chat inteligente | Perguntas e respostas com contexto recuperado (RAG) |
| Interface Dasa | Streamlit com identidade visual azul e branco |
| Guardrails de IA | Sem diagnóstico, sem prescrição, linguagem preventiva |

---

## Problema de negócio

Os relatórios do Genera concentram dados sensíveis e relevantes, mas o formato atual gera fricção:

- **Paciente**: dificuldade de entender riscos e próximos passos
- **Médico**: tempo extra para traduzir o relatório em linguagem acessível
- **Dasa / Genera**: subutilização do valor percebido do exame

O GenReport Simplify AI aumenta autonomia, clareza e engajamento, sem substituir o acompanhamento médico.

### Personas

| Persona | Necessidade |
|---------|-------------|
| **Paciente** | Entender resultados, riscos e hábitos de prevenção em linguagem simples |
| **Médico** | Apoio rápido na comunicação e exploração do relatório |
| **Dasa** | Diferencial de experiência e maior valor do produto Genera |

---

## Como funciona

O fluxo segue uma arquitetura **RAG** em quatro etapas:

1. **Ingestão** — O PDF em `data/raw/genetic_report.pdf` (ou o primeiro `.pdf` da pasta) é lido automaticamente.
2. **Processamento** — Texto extraído (PyMuPDF), limpo e dividido em trechos (*chunks*).
3. **Indexação** — Embeddings (`sentence-transformers/all-MiniLM-L6-v2`) armazenados no ChromaDB em `data/vectordb/`.
4. **Consulta** — A pergunta do usuário recupera os trechos mais relevantes; o modelo **Mistral** (Ollama) gera a resposta usando apenas esse contexto.

Na primeira execução, a indexação pode levar alguns minutos. Nas seguintes, o sistema reutiliza o cache vetorial enquanto o arquivo PDF não for alterado.

### Exemplos de perguntas

- *Quais são meus principais riscos genéticos?*
- *O que significa predisposição aumentada para diabetes tipo 2?*
- *Quais hábitos de prevenção são recomendados com base no meu relatório?*

---

## Arquitetura

```mermaid
flowchart TB
    subgraph Entrada
        PDF["PDF em data/raw/"]
    end

    subgraph Processamento
        EXT["Extração (PyMuPDF)"]
        CLN["Limpeza de texto"]
        CHK["Chunking"]
        EMB["Embeddings (MiniLM)"]
        VDB[("ChromaDB\n data/vectordb")]
    end

    subgraph Consulta
        USR["Pergunta do usuário"]
        RET["Busca semântica (top-k)"]
        LLM["Ollama · Mistral"]
        RSP["Resposta + fontes"]
    end

    subgraph Interface
        ST["Streamlit"]
    end

    PDF --> EXT --> CLN --> CHK --> EMB --> VDB
    USR --> ST --> RET
    VDB --> RET --> LLM --> RSP --> ST
```

<p align="center">
  <img src="assets/Dasa_Solution.drawio.png" alt="Diagrama da solução Dasa" width="80%">
</p>

### Pipeline de dados (PDF → resposta)

```
data/raw/genetic_report.pdf
        ↓
  Extração de texto (parser_pdf)
        ↓
  Limpeza e normalização (text_cleaner)
        ↓
  Divisão em chunks + embeddings (vector_store)
        ↓
  Persistência ChromaDB (cache em data/vectordb)
        ↓
  Pergunta → similarity_search → prompt (prompt_engineering)
        ↓
  LLM Ollama (mistral) → resposta contextualizada
```

---

## Tecnologias

| Camada | Tecnologia |
|--------|------------|
| Interface | [Streamlit](https://streamlit.io/) |
| Orquestração IA | [LangChain](https://www.langchain.com/) |
| LLM local | [Ollama](https://ollama.com/) + modelo `mistral` |
| Embeddings | `sentence-transformers/all-MiniLM-L6-v2` |
| Vetorização | [ChromaDB](https://www.trychroma.com/) |
| PDF | [PyMuPDF](https://pymupdf.readthedocs.io/) (`fitz`) |
| Linguagem | Python 3.10+ |

---

## Estrutura do repositório

```
genreport-ai-streamlit/
├── streamlit_app.py          # Aplicação web principal
├── app/
│   ├── config.py             # Caminhos e constantes (Dasa, data/)
│   ├── parser_pdf.py         # Extração de texto do PDF
│   ├── text_cleaner.py       # Normalização do texto
│   ├── embeddings.py         # Modelo de embeddings (cache)
│   ├── vector_store.py       # ChromaDB: criar ou reutilizar índice
│   ├── report_pipeline.py    # Carregamento automático do relatório
│   ├── rag_engine.py         # Busca + geração com Ollama
│   ├── prompt_engineering.py # System prompt e guardrails
│   ├── ui.py                 # Estilos e componentes visuais Dasa
│   └── main.py               # Modo CLI (terminal)
├── data/
│   ├── raw/                  # Coloque o PDF do relatório aqui
│   └── vectordb/             # Cache do índice vetorial (gerado)
├── .streamlit/
│   └── config.toml           # Tema azul/branco Dasa
├── requirements.txt
└── README.md
```

---

## Pré-requisitos

1. **Python 3.10** (recomendado — é a versão usada pelo `streamlit` no ambiente típico do projeto)
2. **Ollama** instalado e em execução
3. Modelo **mistral** baixado no Ollama:

```bash
ollama pull mistral
```

4. Relatório genético em PDF na pasta `data/raw/`

> **Dica:** Use sempre o mesmo interpretador Python para instalar dependências e rodar o app (`py -3.10 -m pip` e `py -3.10 -m streamlit`).

---

## Instalação e execução

### 1. Clone o repositório e entre na pasta

```bash
cd genreport-ai-streamlit
```

### 2. Crie um ambiente virtual (opcional, recomendado)

```bash
py -3.10 -m venv .venv
.venv\Scripts\activate        # Windows
# source .venv/bin/activate   # Linux/macOS
```

### 3. Instale as dependências

```bash
py -3.10 -m pip install -r requirements.txt
```

### 4. Adicione o relatório PDF

Coloque o arquivo em:

```
data/raw/genetic_report.pdf
```

Ou qualquer outro `.pdf` em `data/raw/` (o sistema usa o primeiro encontrado se `genetic_report.pdf` não existir).

### 5. Inicie o Ollama

Certifique-se de que o serviço Ollama está rodando antes de usar o chat.

### 6. Execute a aplicação web

```bash
py -3.10 -m streamlit run streamlit_app.py
```

Acesse o endereço exibido no terminal (geralmente `http://localhost:8501`).

---

## Interface web (Streamlit)

A interface foi pensada para a identidade **Dasa** (azul `#003DA5` e branco):

- **Hero** com descrição do produto e cards informativos
- **Sidebar** com status do relatório carregado, sugestões de perguntas e aviso médico
- **Chat** interativo com histórico e expander de *fontes utilizadas*
- Botão **Reprocessar relatório** para forçar nova indexação após trocar o PDF

Não é necessário fazer upload: o app lê automaticamente o PDF em `data/raw/`.

---

## Modo terminal (CLI)

Para testar o pipeline sem interface gráfica:

```bash
py -3.10 -m app.main
```

O script carrega o PDF, indexa (ou reutiliza o cache) e abre um loop de perguntas. Digite `sair` para encerrar.

---

## Governança e privacidade

| Aspecto | Abordagem |
|---------|-----------|
| Dados genéticos | Altamente sensíveis — uso apenas local no protótipo |
| Armazenamento | PDF em `data/raw/`; índice em `data/vectordb/` (ambiente local) |
| Guardrails da IA | Sem diagnóstico, sem prescrição, apenas contexto do relatório |
| Responsabilidade | Aviso na interface: não substitui consulta médica |

O *system prompt* em `app/prompt_engineering.py` reforça linguagem simples, tom não alarmista e ênfase em prevenção e acompanhamento profissional.

---

## Equipe

**Enterprise Challenge — Sprint 1 — DASA**

| Integrante | RM | LinkedIn |
|------------|-----|----------|
| Renan de Oliveira Mendes | RM563145 | [Perfil](https://www.linkedin.com/in/renanmendes26/) |
| Ricardo Batah Leone | RM563382 | [Perfil](https://www.linkedin.com/in/ricaleone/) |
| Yuki Watanabe Kuramoto | RM565164 | [Perfil](https://www.linkedin.com/in/yuki-watanabe-kuramoto-858856146/) |
| Rodrigo De Melo Reinaux Porto | RM564242 | [Perfil](https://br.linkedin.com/in/rodrigoreinaux/) |

---

## Próximos passos

- [ ] Resumo automático dos principais riscos na abertura do app
- [ ] Suporte a múltiplos relatórios / perfis de paciente
- [ ] Deploy em ambiente seguro com HTTPS e políticas de retenção de dados
- [ ] Avaliação com usuários reais (pacientes e médicos)
- [ ] Métricas de qualidade das respostas (RAG evaluation)
- [ ] Integração opcional com APIs cloud (OpenAI) mantendo Ollama como padrão local

---

## User stories atendidas

| ID | História | Status |
|----|----------|--------|
| US1 | Como paciente, quero entender meu exame em linguagem simples | Parcial — via chat contextualizado |
| US2 | Como paciente, quero fazer perguntas sobre meu exame | Implementado |
| US3 | Como paciente, quero visualizar um resumo dos principais riscos | Planejado |

---

## Licença e contexto acadêmico

Projeto desenvolvido para fins educacionais no **Enterprise Challenge FIAP**, em parceria com a **Dasa**. O uso de dados genéticos reais deve seguir políticas de privacidade, LGPD e orientação institucional da Dasa.

---

<p align="center">
  <strong>GenReport Simplify AI</strong> — Transformando relatórios genéticos em clareza, prevenção e autonomia.
</p>
