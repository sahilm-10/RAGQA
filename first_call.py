import json
import os
from groq import Groq
from pydantic import BaseModel
from dotenv import load_dotenv

load_dotenv()

class Ticket(BaseModel):
    category: str
    priority: int   # 1 to 5
    summary: str

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

resp = client.chat.completions.create(
    model="openai/gpt-oss-20b",   # check the current name at console.groq.com/docs/models
    messages=[{
        "role": "user",
        "content": (
            "Return only JSON with keys category, priority (1-5), summary for this ticket: "
            "'Invoice INV-204 shows GST at 12% but the client is exempt.'"
        ),
    }],
    temperature=0,
)

text = resp.choices[0].message.content.strip()
# Some models wrap JSON in markdown fences; remove them if present
text = text.removeprefix("```json").removeprefix("```").removesuffix("```").strip()

ticket = Ticket.model_validate(json.loads(text))
print(ticket)