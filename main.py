import os
import json

import requests
from dotenv import load_dotenv

load_dotenv()


def get_model_price_map():
    api_key = os.environ["LANGSMITH_API_KEY"]
    url = "https://api.smith.langchain.com/api/v1/model-price-map"
    headers = {"X-API-Key": api_key}

    response = requests.get(url, headers=headers)
    response.raise_for_status()
    return response.json()


def main():
    models = get_model_price_map()
    print(f"Found {len(models)} model price entries\n")

    for model in models:
        name = model["name"]
        prompt_cost = model["prompt_cost"]
        completion_cost = model["completion_cost"]
        match_pattern = model["match_pattern"]

        print(f"Model: {name}")
        print(f"  Prompt cost:     ${prompt_cost:.10f}/token")
        print(f"  Completion cost: ${completion_cost:.10f}/token")
        print(f"  Match pattern:   {match_pattern}")

        if model.get("prompt_cost_details"):
            print(f"  Prompt details:  {json.dumps(model['prompt_cost_details'])}")
        if model.get("completion_cost_details"):
            print(f"  Completion details: {json.dumps(model['completion_cost_details'])}")
        print()


if __name__ == "__main__":
    main()
