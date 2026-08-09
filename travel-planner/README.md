# nifty-swing-system
### 3. Create and activate the Python environment

```bash
cd /app/travel-planner
uv venv .venv
source .venv/bin/activate
uv sync --group dev
```

### 4. Run the data-loading scripts in order


### 5. Start the API server

```bash
uv run uvicorn app.main:app --reload
```

The app will be available at the local FastAPI endpoint, typically on port 8000 unless your environment overrides it.

### 6. Follow this API flow

Use the APIs in the order below for a smooth first-time experience:

1. Health check
   - GET /health
   - Confirms the app is running correctly.

2. List available stocks
   - GET /stocks/
   - Verifies that the stock universe has been loaded.

3. Inspect a specific stock
   - GET /stocks/{symbol}
   - Example: GET /stocks/RELIANCE

4. Run the scanner
   - POST /scanner/daily-scan
   - Trigger the market scan workflow and collect signals.

5. Get recommendations
   - GET /recommendations/daily
   - Uses the scan results to generate actionable trading recommendations.

6. Run the simulator
   - POST /simulator/orchestrations
   - Submit a simulation request for a symbol and date range.

7. Check simulation status
   - GET /simulator/orchestrations/{job_id}
   - Poll the job status until the result is available.

### 7. Recommended first-time test path

If you want the quickest end-to-end check, use this path:

```bash
uv run python -m scripts.seed_nifty50
uv run python -m scripts.seed_prices
uv run uvicorn app.main:app --reload
```

Then call these endpoints in order:

- GET /health
- GET /stocks/
- POST /scanner/daily-scan
- GET /recommendations/daily

This gives you a simple working path from data loading to analysis and recommendations.

## Main modules and their purpose

### app/api
Handles HTTP endpoints and routes for the application. This is the entry point for clients that need access to stock data, recommendations, scanner output, simulator results, and diagnostics.

### app/agents
Contains specialized agents that perform focused tasks such as market analysis, notifications, recommendations, screening, and RAG-based reasoning.

### app/backtest
Implements the backtesting engine, trade execution logic, portfolio tracking, metrics, reports, and strategy validation. This is where historical strategies can be tested and compared.

### app/scanner
Responsible for scanning the market for candidate stocks or signals based on configured rules and criteria.

### app/recommendation
Contains the recommendation engine that ranks and filters trading ideas for the user.

### app/simulator
Provides simulation support for evaluating how strategies might behave under different market conditions.

### app/indicators
Stores technical indicators and signal-generation logic used by the scanner, recommendation engine, and backtest system.

### app/services
Contains reusable business logic that coordinates data access, processing, and orchestration across the platform.

### app/repositories
Manages database access and persistence for stocks, prices, and other domain entities.

### app/db
Defines the database models, engine setup, and base entities used by the application.

### app/rag
Provides retrieval-augmented generation components for adding context-aware reasoning or document-based support.

### app/llm
Contains LLM-related integration helpers and prompt or model orchestration code.

### app/analytics
Includes performance analytics and reporting utilities for measuring strategy outcomes.

### app/core
Holds shared configuration, exceptions, logging, lifespan management, and application-wide infrastructure helpers.

### app/scheduler and app/workers
Support background jobs and scheduled tasks for recurring data fetching, signal generation, and operational processing.

### app/utils
Provides small helper functions and common utilities used across the codebase.

## Development commands

```bash
uv run python -m pytest
uv run alembic revision --autogenerate -m <comment>
uv run alembic upgrade head
python -m pytest -q tests/test_backtest_fixture_scenarios.py
```

## Notes

- Use [sample-dev-docker-compose.yml](sample-dev-docker-compose.yml) only as a reference template.
- Keep the Dev Container service name as "dockerize_devlopment_swing_trader_app" when adjusting compose settings.
- This repository is a strong starting point for experimentation, but live trading should be approached with caution and proper validation.




A starter scaffold for a swing trading system with API routes, agents, services, repositories, RAG components, and scheduler/workers.

## Daily OHLCV Updater Runbook

Manual updater entry point:

- `python cli.py --all`
- `python cli.py --symbol INFY`
- `python cli.py --symbol NIFTY50`
- `python cli.py --repair INFY`
- `python cli.py --all --force`
- `python cli.py --symbol INFY --start-date 2026-01-01 --end-date 2026-03-31`
- `python cli.py --symbol NIFTY50 --start-date 2026-01-01 --end-date 2026-03-31`

Operational notes:

- Update mode downloads only missing candles after the latest stored date.
- `--symbol NIFTY50` is treated as an alias for updating all active symbols.
- Repair mode deletes one symbol history and backfills full configured history.
- Force mode refreshes today's candle.
- `--start-date` and `--end-date` override the default incremental window.
- Updater commits per symbol and continues on failures.

### Provider Plug-In Registry

Provider selection is resolved through a registry in `app/data/providers/factory.py`.

- Set `MARKET_DATA_PROVIDER` to a registered provider name.
- Add a new provider by implementing `MarketDataProvider` and registering it in the factory.
- CLI wiring does not need to change when a new provider is added to the registry.

### Environment Variables

- `LOG_LEVEL`: Global log level.
- `MARKET_DATA_PROVIDER`: Provider name from registry (default: `yahoo`).
- `MARKET_DATA_TIMEOUT_SECONDS`: Provider request timeout in seconds.
- `MARKET_DATA_RETRY_COUNT`: Retry attempts for download failures.
- `MARKET_DATA_MAX_HISTORY_YEARS`: Backfill depth for symbols with no history.
- `MARKET_DATA_DEFAULT_BATCH_SIZE`: Insert batch size for persistence.
