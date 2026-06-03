# End‑to‑End RAG Pipeline on Databricks – Fixed vs Semantic Chunking + Vector Search + Adaptive Workflow

This project implements a complete Retrieval‑Augmented Generation (RAG) system on Databricks. It parses a research paper PDF, splits text using both fixed‑size and semantic (embedding‑driven) chunking, generates vector embeddings, runs similarity search, and answers user questions via an LLM. The pipeline also includes an **adaptive LangGraph workflow** that falls back to static text files when vector search fails, plus an **MCP agent** with tool‑calling capabilities.

## Key Skills Demonstrated

- **Databricks platform** – Unity Catalog, Volumes, Delta tables with Change Data Feed
- **AI functions** – `ai_parse_document`, `ai_extract` for PDF parsing and metadata extraction
- **Chunking strategies** – fixed‑size overlapping chunks + semantic chunking using embedding distances
- **Embedding generation** – Azure OpenAI `text-embedding-3-small` (or Databricks‑managed `databricks-gte-large-en`)
- **Vector search** – custom cosine similarity implementation + Databricks Managed Vector Search (endpoint + Delta Sync Index)
- **Adaptive RAG (LangGraph)** – retrieve → grade answer → if poor, fallback to static text files
- **MCP (Model Context Protocol) agent** – ReAct agent with tools for vector search, endpoint/index cleanup
- **MLflow integration** – packaged agent for deployment as a `ResponsesAgent`

## Tech Stack

| Component               | Implementation                                                                 |
|-------------------------|--------------------------------------------------------------------------------|
| Platform                | Databricks (notebook, UC, volumes, Delta tables)                              |
| PDF parsing             | `ai_parse_document`, `ai_extract` (Databricks AI functions)                  |
| Chunking                | `MyTextSplitter` (fixed), `MySemanticSplitter` (embedding distance)           |
| Embeddings              | Azure OpenAI `text-embedding-3-small` (also Databricks `gte-large-en`)        |
| Vector search (custom)  | Cosine similarity over embedded chunks                                        |
| Vector search (managed) | Databricks Vector Search endpoint + Delta Sync Index                          |
| LLM                     | Azure OpenAI `gpt-4.1-mini` (LangChain integration)                           |
| Adaptive workflow       | LangGraph (StateGraph, conditional edges, grader node)                        |
| Agent framework         | `mlflow.pyfunc.ResponsesAgent` with MCP tools (`@tool`)                       |
| Execution               | LangGraph `create_react_agent` + AgentExecutor                                |

## Pipeline Overview

The notebook is divided into three parts:

### Part 1 – RAG Implementation from Scratch (Databricks AI functions + manual vector search)

1. **PDF parsing** – `ai_parse_document` extracts structured JSON content from `/Volumes/.../rag_research_paper.pdf`.
2. **Metadata extraction** – `ai_extract` pulls title and authors; knowledge base table populated.
3. **Plain text extraction** – regex‑based to strip JSON markup.
4. **Chunking**:
   - **Fixed** – `MyTextSplitter` (512 chars, 50 overlap) → 141 chunks.
   - **Semantic** – `MySemanticSplitter` splits on natural sentence boundaries, combines adjacent sentences with `buffer_size=1`, embeds each combined window, then cuts where cosine distance > `0.15`. → 322 chunks.
5. **Embedding generation** – Azure OpenAI embeddings for all chunks (with rate‑limit handling).
6. **Vector search (custom)** – `VectorSearch` class computes cosine similarity between query and all chunk embeddings, returns top‑k.
7. **RAG pipeline** – `RAGPipeline` retrieves top‑3 chunks, formats them as context, and calls `AzureChatOpenAI` to answer.
8. **Comparison** – Fixed vs semantic chunking results are printed; semantic chunks produce more focused, coherent answers.

### Part 2 – Databricks Managed Vector Search + Agentic RAG Flow

1. **Data preparation** – `fixed_chunks` table gets a `chunk_id` primary key and Change Data Feed enabled.
2. **Vector Search Endpoint** – created via `VectorSearchClient` (standard tier) – must be `ONLINE` before index creation.
3. **Vector Index** – `create_delta_sync_index` on `processed_data.fixed_chunks`, embedding model `databricks-gte-large-en`, pipeline type `TRIGGERED`. Index syncs automatically.
4. **Adaptive RAG with LangGraph** – defines `GraphState` (`question`, `context`, `initial_answer`, `grade`, `final_answer`, `category`).
   - **Nodes**: `local_rag_node` (retrieves + generates), `grader_node` (evaluates answer relevance using structured output), `file_fallback_node` (reads from `/text_documents/databricks_info.txt` or `azure_info.txt` based on `router_chain` classification).
   - **Edges**: START → local_rag_node → grader_node → conditional router → END (if grade=yes) or file_fallback_node → END.
5. **Testing** – Questions about `SearchAgent-X` stay in vector search (grade=yes). Questions about Databricks or Azure fall back to text files (grade=no → fallback).

### Part 3 – MCP (Model Context Protocol) Agent

- **Agent config** – `agent_config.yml` defines Azure OpenAI LLM and MCP server (`unity_catalog` with functions `ai_search`, `execute_python`).
- **Tools**:
  - `vector_search_tool` – wraps the semantic vector search.
  - `vector_store_endpoint_cleanup` – deletes all endpoints.
  - `vector_store_index_cleanup` – deletes a specific index by name.
- **Agent class** – `MCPVectorSearchAgent` inherits from `mlflow.pyfunc.ResponsesAgent`. Inside `predict()` it initialises the LLM, binds tools, and runs a LangGraph ReAct agent.
- **Testing** – The agent correctly answers questions about its own tools and the cleanup function.

## Results (Excerpts)

- **Fixed chunking** → more fragments, sometimes cuts across topics.
- **Semantic chunking** → higher relevance scores, cleaner context, more accurate answers.
- **Adaptive workflow** – question about “SearchAgent‑X” → vector search → grade yes → answer directly from paper.
- **Fallback** – “What is Databricks?” → vector search fails (paper doesn’t cover it) → grade no → reads `databricks_info.txt` → returns correct description.
- **MCP agent** – correctly identifies its three tools and explains their purpose.

## How to Run

1. **Clone the notebook** into a Databricks workspace with:
   - Unity Catalog enabled.
   - AI Functions (`ai_parse_document`, `ai_extract`) available.
   - Databricks Vector Search endpoint creation permissions.
   - Azure OpenAI endpoint configured (see environment variables in notebook).
2. **Upload the research paper PDF** to the volume `/Volumes/24030009_pa3/default/rag_documents/rag_research_paper.pdf`.
3. **Create the required catalogs/schemas/volumes** – the notebook includes a setup cell.
4. **Run cells sequentially** – some cells (semantic chunking, embedding generation, vector endpoint creation) take significant time.
5. **For the MCP agent**, ensure `mlflow[databricks]` and `databricks-agents` are installed (`%pip install` cells provided).

## File Structure
