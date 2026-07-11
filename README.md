# OrdinaryAI — Route Analysis & Execution Evidence Engine

[![Base L2](https://img.shields.io/badge/Network-Base%20Mainnet%20(8453)-blue?style=flat-square)](https://base.org)
[![A2A Compatible](https://img.shields.io/badge/A2A%20Protocol-CROO%20Agent%20Ready-10B981?style=flat-square)](https://croo.network)
[![License: MIT](https://img.shields.io/badge/License-MIT-purple.style=flat-square)](LICENSE)

> **Our Single Core Promise:**  
> *"Before you execute a trade on Base L2, we show you verified evidence that helps you make a better decision."*

---

## ⚡ What is OrdinaryAI?

Most DeFi analytics platforms try to act as black-box "AI Copilots" or "Prediction Engines" that tell you what to trade. **OrdinaryAI takes the opposite approach.** We are an **Execution Evidence Engine**: we do not make financial decisions on your behalf. Instead, we independently verify quote execution quality side-by-side across multiple on-chain liquidity providers and present verifiable mathematical evidence so **you decide**.

```
Swap Request ($5,000 USDC -> ETH)
       │
       ▼
Collect Live Quotes ───► ✓ 0x API v1 (Live Order Book / Multi-Pool RFQ)
       │            ───► ✓ LI.FI API v1 (Live Cross-Bridge & DEX Router)
       │            ───► ✓ Base Mainnet RPC (Real-Time Gas & Block Height)
       ▼
Compare Execution & Slippage Drag
       │
       ▼
Present Verifiable Evidence (Current Route vs Better Route vs Delta)
       │
       ▼
You Decide (Execute Private Route or Keep Default)
```

---

## 🛑 The 3 Core Commandments of Our Architecture

### 1. Never Fake Numbers (`Zero Hallucination Policy`)
If an external API (`0x` or `LI.FI`) is rate-limited, delayed, or unconfigured, OrdinaryAI will **never** invent fake dollar savings or hardcode synthetic liquidity figures as live facts. The engine safely falls back to deterministic AMM simulation (`x * y = k`) and explicitly labels the output as:
* `status`: `"SIMULATION_OFFLINE_BASELINE (Not for live execution)"`
* `provenance_label`: `"Simulated Baseline Snapshot (Estimated at Block #45,391,298)"`

### 2. Facts Over Jargon (`No Corporate Hype`)
We eliminate subjective buzzwords (`"institutional"`, `"tamper-proof"`, `"guarantees"`). We let empirical gas deltas (`-$1.35 vs single pool`), exact block heights (`Block #45,391,298`), and verified pool depths speak for themselves.

### 3. A2A First (`Autonomous Agent & Human Alignment`)
Whether queried by a human trader through our Next.js interface (`http://localhost:3000`) or by an autonomous trading agent (`A2A`) on `agent.croo.network`, the verification engine delivers an ultra-clean, standardized payload.

---

## 🤖 For CROO Developers: Autonomous Agent API (`POST /analyze`)

If you are building an autonomous trading agent that needs to verify swap routes before signing on-chain transactions, query our exact 5-key endpoint:

### Endpoint
`POST http://localhost:8000/analyze`  
*(Also available via `POST /api/v1/analyze` and `POST /api/v1/verification/route-evidence`)*

### Request Payload
```json
{
  "from_token": "USDC",
  "to_token": "ETH",
  "amount": 5000.0
}
```

### Response Structure (`Strict 5-Key Output`)
```json
{
  "response": "ADVANTAGE_FOUND",
  "current_route": {
    "provider": "0x Multi-Pool Aggregator",
    "expected_output": 4996.65,
    "token": "ETH"
  },
  "default_alternative": {
    "provider": "Default Single Pool (Uniswap V3)",
    "expected_output": 4989.55,
    "token": "ETH"
  },
  "evidence": {
    "source": "Base Mainnet L2 Liquidity Pools",
    "pool_depth_usd": 8500000.0,
    "status": "LIVE_VERIFIED_ORDER_BOOK",
    "timestamp": "2026-07-11T08:03:25.502613+00:00"
  },
  "confidence": "99.4% Verified On-Chain Depth",
  "net_savings_usd": 7.10
}
```

---

## 🛠️ Quick Start & Local Development

### Prerequisites
* **Python 3.11+**
* **Node.js 20+**
* **Docker & Docker Compose** *(Optional for one-click containers)*

---

### Option A: Local Run (`Terminal`)

1. **Clone the Repository**
   ```bash
   git clone https://github.com/ayushgupta704/OridanaryAI.git
   cd OridanaryAI
   ```

2. **Launch the FastAPI Verification Backend (`Port 8000`)**
   ```bash
   cd backend
   pip install -r requirements.txt
   python -m uvicorn main:app --reload --port 8000
   ```

3. **Launch the Next.js Verification Pad (`Port 3000`)**
   In a separate terminal:
   ```bash
   cd frontend
   npm install
   npm run dev
   ```

---

### Option B: One-Click Docker Compose (`Isolated Containers`)

You can launch both microservices simultaneously using Docker:
```bash
docker compose up --build -d
```
* 🐍 **Backend Verification API**: `http://localhost:8000`
* ⚛️ **Next.js Single-Screen Pad**: `http://localhost:3000`

---

### Option C: Cloud Blueprint (`Render / Railway / Vercel`)

Our repository includes a pre-configured [render.yaml](render.yaml) for instant deployment:
1. Push your changes to GitHub.
2. In **Render.com**, select **New $\rightarrow$ Blueprint** and connect this repository.
3. Render automatically provisions your FastAPI A2A backend and Next.js frontend with linked environment variables.

---

## 🔑 Environment Configuration (`backend/.env`)

To enable live order-book queries across Base mainnet, populate `backend/.env`:
```ini
BASE_RPC_URL=https://mainnet.base.org
ZEROX_API_KEY=your_0x_api_key_here
LIFI_API_KEY=your_lifi_api_key_here
DATABASE_URL=sqlite:///./ordinary_ai.db
```
*(If keys are left blank, our engine automatically and transparently defaults to `SIMULATION_OFFLINE_BASELINE`.)*

---

## 📂 Repository Structure

```
├── backend/                  # FastAPI Python Verification & A2A Daemon
│   ├── app/
│   │   ├── core/config.py    # Environment & Settings Loader
│   │   ├── database/         # SQLModel Schema & Models
│   │   └── services/intelligence/
│   │       ├── data_collector.py     # Live Hybrid Collector (0x, LI.FI, RPC, AMM)
│   │       ├── explanation_engine.py # Route Verification & Evidence formatting
│   │       └── feature_engine.py     # Behavioral & Gas Leakage Metrics
│   ├── main.py               # REST Endpoints (/analyze, /route-evidence, /topup)
│   └── Dockerfile            # Production Containerization
├── frontend/                 # Next.js Single-Screen Verification Pad
│   ├── src/app/page.tsx      # Main Interactive Workspace & Route Pad
│   └── package.json
├── docker-compose.yml        # Multi-Container Orchestration
└── render.yaml               # Cloud Blueprint Configuration
```
