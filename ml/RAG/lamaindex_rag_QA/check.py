from dotenv import load_dotenv
import os
from openai import OpenAI

# 1️⃣ Load environment variables from .env
load_dotenv()

# 2️⃣ MANUALLY choose which key to test
# Change this value by hand each time
valid=0
invalid=0
KEY_NAME = ""
for i in range(1, 51):
    KEY_NAME = f"OPENAI_KEY_{i:02d}"
    # KEY_NAME = "OPENAI_KEY_02"

# 3️⃣ Read the selected key
    api_key = os.getenv(KEY_NAME)

    if not api_key:
        raise RuntimeError(f"{KEY_NAME} not found in .env file")

    print(f"Using {KEY_NAME}")
    print("Key starts with:", api_key[:8])

    # 4️⃣ Create OpenAI client
    client = OpenAI(api_key=api_key)

    # 5️⃣ Minimal, cheapest validation request
    try:
        client.embeddings.create(
            model="text-embedding-3-small",
            input="test"
        )
        valid+= 1
        print("✅ API key is VALID")
    except Exception as e:
        print("❌ API key is INVALID")
        print(e)
        invalid += 1
print(f"\nSummary: {valid} valid, {invalid} invalid keys out of 50 tested.")