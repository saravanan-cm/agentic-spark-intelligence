# Agentic Spark Data Intelligence Platform

Multi-agent system on top of Apache Spark. Profiles datasets, detects anomalies, suggests Spark optimizations, and estimates infrastructure cost. Orchestrated via LangGraph.

## What this does

Takes a dataset, runs it through Spark profiling, then passes structured metadata through a graph of specialized agents:

- **Data Quality Agent** — validation rules, pattern detection, PySpark validation code, business risk flags
- **Anomaly Detection Agent** — skew risks, shuffle bottlenecks, distribution anomalies, monitoring metrics
- **Optimization Agent** — partition strategies, broadcast joins, caching, memory tuning, file format recommendations
- **Cost Estimation Agent** — dataset size estimation, shuffle volume, executor config, cost per run, risk level

Each agent receives profiling output and returns structured JSON. No agent does file I/O directly — all state flows through the graph.

## Architecture

1. **Dataset Upload** — CSV or structured file is loaded via Streamlit UI or script.
2. **Spark Profiling Engine** — Runs on PySpark. Extracts row counts, null stats, distinct values, numeric distributions, schema, and skew indicators.
3. **Structured Metadata** — Profiling output is normalized into a JSON structure that all downstream agents consume.
4. **LangGraph Orchestrator** — Stateful graph that routes metadata through agents. Handles conditional execution and state transitions.
5. **Agent Layer** — Four independent agents run against the profiling metadata:
   - Data Quality Agent — validation rules, suspicious patterns, PySpark validation code
   - Anomaly Detection Agent — skew risks, shuffle bottlenecks, distribution anomalies
   - Spark Optimization Agent — partitioning, broadcast joins, caching, memory tuning
   - Cost Estimation Agent — dataset size, shuffle volume, executor config, cost per run
6. **Unified Intelligence Report** — Aggregated output from all agents, structured as JSON. Can be rendered in Streamlit or consumed programmatically.

## Profiling Engine

Runs on Spark. Produces:

- Row/column counts
- Null and distinct value stats
- Numeric distributions
- Schema inference
- Skew indicators

## Conditional Routing

The graph includes decision nodes:

- Skips optimization for small datasets
- Routes based on dataset scale, anomaly severity, cost risk
- Extensible — add new routing conditions without touching agent logic

## Tech Stack

- Python 3.11
- PySpark
- LangGraph
- OpenAI API
- Streamlit (UI)

## Running Locally

### Prerequisites

- Python 3.11+
- Java 17 (required by Spark)

### Install

```bash
pip install -r requirements.txt
```

### Run the pipeline

```bash
python run_langgraph_pipeline.py
```

### Run the Streamlit UI

```bash
streamlit run streamlit_app.py
```

Upload a CSV, get the full report.

## Design Notes

- Agents are stateless. Graph is stateful.
- All inter-agent communication goes through LangGraph state.
- Outputs are structured JSON — no free-text summaries between agents.
- Separation of concerns: profiling, reasoning, orchestration, and reporting are all independent modules.
- Conditional routing keeps execution efficient — not every agent runs on every dataset.