import streamlit as st
import pandas as pd
import numpy as np
import os
from datetime import datetime, timedelta

st.set_page_config(page_title="Enterprise DevOps Control Tower", layout="wide")
st.title("🛡️ Cloud Infrastructure Operations Control Tower")
st.subheader("Real-Time Telemetry & System Security Intelligence Platform")
st.markdown("---")

# Stable plain-text data pathway for guaranteed deployment uptime
CSV_FILE_PATH = "data/cloud_infrastructure_telemetry.csv"

# --- DEVOPS TELEMETRY GENERATION ENGINE ---
@st.cache_data
def seed_infrastructure_telemetry():
    """
    Generates enterprise server logs natively inside the cloud container.
    Provides deep technical tracking data with zero external dependencies.
    """
    if not os.path.exists(CSV_FILE_PATH):
        np.random.seed(42)
        records = 200
        
        # Define production nodes and clusters
        nodes = ['NG-Lagos-Edge-01', 'NG-Lagos-Edge-02', 'EU-West-Mainframe', 'US-East-Cluster', 'ZA-Joburg-DataHub']
        environments = ['Production', 'Staging', 'Auth-Gateway', 'CoreDB-Replica']
        
        # Base Timeline
        base_time = datetime.now()
        
        df = pd.DataFrame({
            'log_id': [f"LOG-2026-{i:04d}" for i in range(1, records + 1)],
            'timestamp': [(base_time - timedelta(minutes=int(i*7))).strftime('%Y-%m-%d %H:%M:%S') for i in range(records)],
            'node_id': np.random.choice(nodes, records),
            'environment': np.random.choice(environments, records, p=[0.5, 0.2, 0.15, 0.15]),
            'cpu_utilization_pct': np.random.uniform(15.0, 98.0, records).round(1),
            'memory_usage_gb': np.random.uniform(8.0, 64.0, records).round(1)
        })
        
        # Advanced Algorithmic Bottleneck & Security Modeling
        df['network_latency_ms'] = df['node_id'].apply(
            lambda n: np.random.uniform(120.0, 350.0) if 'NG-Lagos' in n else np.random.uniform(15.0, 85.0)
        ).round(1)
        
        df['dropped_packets'] = np.random.poisson(lam=2, size=records)
        df.loc[df['cpu_utilization_pct'] > 85, 'dropped_packets'] += np.random.randint(10, 50, size=len(df[df['cpu_utilization_pct'] > 85]))
        
        # Incident Threat Level Heuristics
        df['incident_status'] = df.apply(
            lambda row: 'CRITICAL THREAT' if row['cpu_utilization_pct'] > 90.0 and row['dropped_packets'] > 25
            else 'WARNING (Degraded)' if row['cpu_utilization_pct'] > 75.0 or row['network_latency_ms'] > 200.0
            else 'HEALTHY', axis=1
        )
        
        os.makedirs('data', exist_ok=True)
        df.to_csv(CSV_FILE_PATH, index=False)

# Seed telemetry quietly
seed_infrastructure_telemetry()

# --- INFRASTRUCTURE ANALYTICS VISUALIZATION LAYER ---
if os.path.exists(CSV_FILE_PATH):
    df = pd.read_csv(CSV_FILE_PATH)
    
    # Calculate Live Core Infrastructure Metrics
    total_logs = len(df)
    avg_cpu = df['cpu_utilization_pct'].mean()
    avg_latency = df['network_latency_ms'].mean()
    critical_alerts = len(df[df['incident_status'] == 'CRITICAL THREAT'])
    
    # Row 1: KPI Scorecards
    col1, col2, col3, col4 = st.columns(4)
    col1.metric("Active Streams Tracked", f"{total_logs} Nodes")
    col2.metric("Cluster Avg CPU Load", f"{avg_cpu:.1f}%")
    col3.metric("Global Mean Latency", f"{avg_latency:.1f} ms")
    col4.metric("Active Incident Responses", f"🚨 {critical_alerts} Breaches", delta_color="inverse")
    
    st.markdown("---")
    
    # Row 2: Performance & Network Visualizations
    left, right = st.columns(2)
    
    with left:
        st.subheader("📊 Average Compute Utilization by Regional Node")
        node_cpu = df.groupby("node_id")["cpu_utilization_pct"].mean()
        st.bar_chart(node_cpu)
        
    with right:
        st.subheader("🌐 Network Latency Distribution Profile (ms)")
        node_latency = df.groupby("node_id")["network_latency_ms"].mean()
        st.bar_chart(node_latency)
        
    st.markdown("---")
    
    # Row 3: Security & Incident Stream Log
    st.subheader("📋 Core Systems Telemetry Stream & Security Log")
    
    status_filter = st.selectbox("Filter Stream by System Health:", ["All Streams", "HEALTHY", "WARNING (Degraded)", "CRITICAL THREAT"])
    if status_filter != "All Streams":
        display_df = df[df['incident_status'] == status_filter]
    else:
        display_df = df
        
    st.dataframe(display_df, use_container_width=True)

else:
    st.error("Infrastructure Telemetry Engine Initialization Failure.")
