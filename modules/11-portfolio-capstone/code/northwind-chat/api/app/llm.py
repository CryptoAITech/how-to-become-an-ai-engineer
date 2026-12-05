"""Stream an answer from any OpenAI-compatible server (a provider, the course's local stand-in, Ollama or vLLM)."""
from openai import AsyncOpenAI


def client(base_url, api_key):
    return AsyncOpenAI(base_url=base_url, api_key=api_key, timeout=60, max_retries=1)


async def stream_answer(c, model, rules, prompt, max_tokens=200):
    """Yields {"delta": text} pieces as they arrive, then one {"usage": (tokens_in, tokens_out)}."""
    stream = await c.responses.create(model=model, instructions=rules, input=prompt,
                                      max_output_tokens=max_tokens, stream=True)
    async for ev in stream:
        if ev.type == "response.output_text.delta":
            yield {"delta": ev.delta}
        elif ev.type == "response.completed":
            yield {"usage": (ev.response.usage.input_tokens, ev.response.usage.output_tokens)}
