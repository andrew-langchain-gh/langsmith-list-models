# langsmith-api-models

Fetches and displays model pricing data from the [LangSmith Model Price Map API](https://api.smith.langchain.com/docs#/model-price-map/read_model_price_map_api_v1_model_price_map_get).

## Setup

```bash
uv sync
cp .env.example .env
# Fill in your LANGSMITH_API_KEY in .env
```

## Usage

```bash
uv run python main.py
```

Prints all model price entries including per-token prompt/completion costs, match patterns, and cost detail breakdowns (cached, flex, priority tiers).
