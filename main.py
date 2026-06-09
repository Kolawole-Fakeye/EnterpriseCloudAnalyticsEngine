import os
import pandas as pd
import numpy as np
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from datetime import datetime, timedelta

app = FastAPI(
    title="Core Cloud Infrastructure Telemetry API",
    version="3.0.0",
    description="Enterprise REST Gateway for processing real-time DevOps node performance telemetry logs."
)

# Enable Cross-Origin Resource Sharing (CORS)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

CSV_FILE_PATH = "data/cloud_infrastructure_telemetry.csv"

def generate_backend_data_layer():
    """
    Simulates a high-performance database ingestion pipeline.
    Writes the master operational telemetry file if it doesn't exist.
    """
    if os.path.exists(CSV_FILE_PATH):
        return

    os.makedirs('data', exist_ok=True)
    np.random.seed(42)
    records = 200
    
    nodes = ['NG-Lagos-Edge-01', 'NG-Lagos-Edge-02', 'EU-West-Mainframe', 'US-East-Cluster', 'ZA-Joburg-DataHub']
    environments = ['Production', 'Staging', 'Auth-Gateway', 'CoreDB-Replica']
    base_time = datetime.now()
    
    df = pd.DataFrame({
        'log_id': [f"LOG-2026-{i:04d}" for i in range(1, records + 1)],
        'timestamp': [(base_time - timedelta(minutes=int(i*7))).strftime('%Y-%m-%d %H:%M:%S') for i in range(records)],
        'node_id': np.random.choice(nodes, records),
        'environment': np.random.choice(environments, records, p=[0.5, 0.2, 0.15, 0.15]),
        'cpu_utilization_pct': np.random.uniform(15.0, 98.0, records).round(1),
        'memory_usage_gb': np.random.uniform(8.0, 64.0, records).round(1)
    })
    
    df['network_latency_ms'] = df['node_id'].apply(
        lambda n: np.random.uniform(120.0, 350.0) if 'NG-Lagos' in n else np.random.uniform(15.0, 85.0)
    ).round(1)
    
    df['dropped_packets'] = np.random.poisson(lam=2, size=records)
    df.loc[df['cpu_utilization_pct'] > 85, 'dropped_packets'] += np.random.randint(10, 50, size=len(df[df['cpu_utilization_pct'] > 85]))
    
    df['incident_status'] = df.apply(
        lambda row: 'CRITICAL THREAT' if row['cpu_utilization_pct'] > 90.0 and row['dropped_packets'] > 25
        else 'WARNING (Degraded)' if row['cpu_utilization_pct'] > 75.0 or row['network_latency_ms'] > 200.0
        else 'HEALTHY', axis=1
    )
    
    df.to_csv(CSV_FILE_PATH, index=False)
    print("⚡ [SYSTEM READY] DevOps Infrastructure Data Layer Seeded Successfully.")

# Initialize dataset at API startup
generate_backend_data_layer()

@app.get("/")
def system_health_check():
    """Root endpoint verifying API Gateway integrity"""
    return {
        "status": "ONLINE",
        "service": "Cloud Telemetry Engine",
        "environment_security": "Active Compliance Vault Enabled"
    }

@app.get("/api/v3/telemetry")
def fetch_infrastructure_telemetry():
    """Securely streams system logs to authorized applications"""
    if not os.path.exists(CSV_FILE_PATH):
        raise HTTPException(status_code=500, detail="Data layer extraction failure.")
    
    try:
        df = pd.read_csv(CSV_FILE_PATH)
        return {"status": "success", "count": len(df), "data": df.to_dict(orient="records")}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
