import streamlit as st
import json
from app.orchestrator.langgraph_flow import build_graph

st.title("Agentic Spark Data Intelligence Platform")

uploaded_file = st.file_uploader("Upload Dataset (CSV)", type=["csv"])

if uploaded_file:
    import pandas as pd
    df = pd.read_csv(uploaded_file)
    df.to_csv("temp.csv", index=False)

    from app.spark_engine.session import get_spark_session
    from app.spark_engine.loader import load_dataset
    from app.profiling.profiler import profile_dataset

    spark = get_spark_session()
    spark_df = load_dataset(spark, "temp.csv")
    profile = profile_dataset(spark_df)

    graph = build_graph()
    result = graph.invoke({"profile": profile})

    st.json(result["final_report"])