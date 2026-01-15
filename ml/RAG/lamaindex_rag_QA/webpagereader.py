from dotenv import load_dotenv
import os

# 1️⃣ Load environment variables FIRST
load_dotenv()

# Optional sanity check
api_key = os.getenv("OPENAI_API_KEY")
if not api_key:
    raise RuntimeError("OPENAI_API_KEY not found in environment")
print("OPENAI_API_KEY loaded ✔")

# 2️⃣ LlamaIndex imports
from llama_index.core import VectorStoreIndex, Settings
from llama_index.readers.web import SimpleWebPageReader
from llama_index.embeddings.openai import OpenAIEmbedding
from llama_index.llms.openai import OpenAI

# 3️⃣ Explicit model configuration (BEST PRACTICE)
Settings.embed_model = OpenAIEmbedding(
    model="text-embedding-3-small"
)

Settings.llm = OpenAI(
    model="gpt-4o-mini",
    temperature=0.0
)

# 4️⃣ Main logic
def main(url: str) -> None:
    print("Loading webpage...")
    documents = SimpleWebPageReader(
        html_to_text=True
    ).load_data(urls=[url])

    print(f"Loaded {len(documents)} document(s)")

    print("Creating vector index...")
    index = VectorStoreIndex.from_documents(documents)

    print("Index created ✔")

    # 5️⃣ Query engine
    query_engine = index.as_query_engine()

    question = "Summarize this article in 5 bullet points"
    print("\nQuestion:", question)

    response = query_engine.query(question)

    print("\nAnswer:\n")
    print(response)

# 6️⃣ Entry point
if __name__ == "__main__":
    main(
        url="https://www.teachermagazine.com/au_en/articles/top-50-finalists-announced-for-the-global-teacher-prize-2026"
    )
