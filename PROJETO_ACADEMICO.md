# 🍳 IntelliChef: Plataforma de RAG Baseada em GPT para Contextos Culinários

## 📝 Visão Geral do Projeto

Este projeto é uma implementação académica de uma **plataforma baseada em GPT** que utiliza **RAG (Retrieval-Augmented Generation)** para fornecer assistência culinária contextualizada. O projeto cumpre o requisito de criar uma "plataforma de GPTs com RAG aplicados a contextos específicos usando dados estruturados e não estruturados."

### 🎯 Objetivo
Construir um assistente de IA especializado (IntelliChef) que auxilia os utilizadores com recomendações de receitas, planeamento de refeições e dúvidas culinárias, fundamentando as respostas da IA numa base de conhecimento curada de dados estruturados e literatura culinária não estruturada.

---

## 🏗️ Arquitetura Técnica

A plataforma segue uma arquitetura moderna inspirada em microserviços:

### 1. Camada de Ingestão de Dados (`/ingestion`)
Gere o processamento e indexação de diversas fontes de dados:
- **Dados Não Estruturados**: Extrai texto de livros de receitas em PDF (`cookbook.pdf`) usando PyMuPDF e divide-o em segmentos (chunks) usando o `RecursiveCharacterTextSplitter` da LangChain.
- **Dados Estruturados**: Procura metadados de receitas em APIs externas e sincroniza os detalhes dos registos numa base de dados PostgreSQL.
- **Vetorização**: Utiliza o `SentenceTransformer` (all-MiniLM-L6-v2) para converter segmentos de texto em embeddings de alta dimensão.

### 2. Base de Conhecimento (Camada de Recuperação)
- **Base de Dados Vetorial**: O **Qdrant** é utilizado para armazenar embeddings e realizar pesquisas de similaridade semântica. Isto permite que o sistema encontre receitas relevantes mesmo quando as palavras-chave não coincidem exatamente.
- **Base de Dados Relacional**: O **PostgreSQL** (via Supabase) armazena informações estruturadas, como preferências do utilizador, planos de refeições e atributos normalizados de receitas.

### 3. Orquestrador Backend (`/backend`)
Uma aplicação **FastAPI** que gere o ciclo de vida do RAG:
- **Serviço de Pesquisa**: Interface com o Qdrant para recuperar os K segmentos de contexto mais relevantes para qualquer consulta do utilizador.
- **Serviço de LLM**: Liga-se a Modelos de Linguagem avançados (via Groq/Mistral) para gerar respostas.
- **Aumento Contextual**: Injeta o contexto recuperado num prompt de sistema personalizado, garantindo que a IA "conhece" receitas específicas antes de responder.

### 4. Interface Frontend (`/frontend`)
Uma aplicação web em **Angular 19** que fornece:
- **Chat Interativo**: Uma interface em tempo real para consultar a IA.
- **Exibições Estruturadas**: Componentes visuais para renderizar receitas, listas de ingredientes e instruções de preparação obtidas da saída estruturada da IA.
- **Design Responsivo**: Interface moderna focada na usabilidade num ambiente de cozinha.

---

## 🔄 O Fluxo de Trabalho RAG

1.  **Ingestão**: PDFs culinários e dados de API são processados e armazenados no Qdrant.
2.  **Consulta**: O utilizador pergunta: *"Como faço um jantar de frango com poucos hidratos de carbono?"*
3.  **Recuperação**: O sistema pesquisa no Qdrant por "frango low-carb" e recupera blocos de texto específicos dos livros de receitas indexados.
4.  **Aumento**: O prompt torna-se: *"Usando o seguinte contexto: [Segmentos Recuperados], responde à pergunta do utilizador: [Consulta do Utilizador]"*.
5.  **Geração**: O modelo GPT gera uma resposta de receita estruturada baseada no contexto fornecido.

---

## 🎓 Alinhamento com Requisitos Académicos

| Requisito | Implementação no IntelliChef |
| :--- | :--- |
| **Plataforma de GPTs** | Assistente de IA personalizado focado no contexto culinário com prompts de sistema especializados. |
| **RAG (Retrieval-Augmented Generation)** | Pipeline completo desde a vetorização até à recuperação semântica e injeção de prompt. |
| **Contextos Específicos** | Exclusivamente focado em Gastronomia e Planeamento de Refeições. |
| **Dados Não Estruturados** | Leitura de PDFs e processamento de texto bruto de livros de cozinha. |
| **Dados Estruturados** | Integração com PostgreSQL e metadados de receitas via API. |

---

## 🚀 Roteiro Futuro
- **Suporte Multi-modal**: Geração de receitas a partir de imagens.
- **Integração de Voz**: Assistência culinária mãos-livres.
- **RAG Personalizado**: Ponderação dos resultados de pesquisa com base nas restrições dietéticas do utilizador armazenadas na base de dados.
