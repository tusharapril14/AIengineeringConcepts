import os
from dataclasses import dataclass
from dotenv import load_dotenv
load_dotenv()
from openai import OpenAI

@dataclass
class Provider:
    name: str
    env_var: str
    is_free: bool
    base_url: str | None
    model: str


PROVIDERS = [
    Provider(
        name="Groq",
        env_var="GROQ_API_KEY",
        is_free=True,
        base_url="https://api.groq.com/openai/v1",
        model="openai/gpt-oss-120b",
    ),
    Provider(
        name="OpenAI",
        env_var="OPENAI_API_KEY",
        is_free=False,
        base_url=None,
        model="gpt-4o-mini"
    )
]

def select_provider() -> Provider:
    for p in PROVIDERS:
        if os.getenv(p.env_var):
            return p
    raise RuntimeError("No valid provider found.")

def get_client() -> tuple[OpenAI, str, Provider]:
    provider = select_provider()
    api_key = os.getenv(provider.env_var)
    client_kwargs = {"api_key": api_key}
    if provider.base_url:
        client_kwargs["base_url"] = provider.base_url
    client = OpenAI(**client_kwargs)

    return client, provider.model, provider
