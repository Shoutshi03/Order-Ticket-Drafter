from prompt import build_prompt
from schema import Draft

prompt = build_prompt(
    "Where is my order #A4123?",
    {
        "order_id": "A4123",
        "status": "shipped",
        "carrier": "DHL",
        "last_scan": "2026-08-12, Leipzig",
    },
)

print(prompt)

example_output = {
    "reply": "Your order is with DHL. Its latest scan was in Leipzig on 12 August.",
    "used_facts": ["status", "carrier", "last_scan"],
    "needs_human": False,
}

print(Draft.model_validate(example_output))

import os
from openai import OpenAI

if api_key := os.environ.get("OPENROUTER_API_KEY"):
    client = OpenAI(
        base_url="https://openrouter.ai/api/v1",
        api_key=api_key,
    )

    response = client.chat.completions.create(
        model="openai/gpt-4o-mini",
        messages=[
            {"role": "system", "content": prompt["system"]},
            {"role": "user", "content": prompt["user"]},
        ],
        response_format={"type": "json_object"},
    )

    raw_json = response.choices[0].message.content
    draft = Draft.model_validate_json(raw_json)
    print(draft)
else:
    print("OPENROUTER_API_KEY is not set; skipping OpenRouter API call.")
