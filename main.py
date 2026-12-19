from groq import Groq
from dotenv import load_dotenv
import os

load_dotenv()

client = Groq(api_key=os.getenv("groq_api_key"))

completion = client.chat.completions.create(
    model="openai/gpt-oss-120b",
    messages=[
        {
            "role": "system",
            "content": "You are a helpful assistant that evaluates resumes and provides feedback.",
        },
        {
            "role": "user",
            "content": "Please evaluate the following resume and provide feedback:\n\n[Insert Resume Content Here]",
        },
    ],
)

print(completion.choices[0].message.content)