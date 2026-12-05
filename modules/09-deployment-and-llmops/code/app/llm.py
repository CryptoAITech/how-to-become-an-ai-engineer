"""One call to the model, through any OpenAI-compatible server: the provider, the local stand-in, Ollama or vLLM."""
from typing import Literal
from openai import OpenAI
from pydantic import BaseModel

class Cited(BaseModel):                       # structured output: the citation is a field, not free text
    answer: str
    source: Literal[1, 2, 3]

def client(base_url, api_key):
    return OpenAI(base_url=base_url, api_key=api_key, timeout=60, max_retries=1)

def generate(c, api, model, rules, prompt):
    """Returns (Cited, input tokens, output tokens)."""
    if api == "chat":                         # chat completions: Ollama and vLLM support structured output here
        r = c.chat.completions.parse(model=model, response_format=Cited, temperature=0,
                                     messages=[{"role": "system", "content": rules},
                                               {"role": "user", "content": prompt}])
        return r.choices[0].message.parsed, r.usage.prompt_tokens, r.usage.completion_tokens
    r = c.responses.parse(model=model, instructions=rules, input=prompt, text_format=Cited)
    return r.output_parsed, r.usage.input_tokens, r.usage.output_tokens
