from retriever import get_retriever
from llm import get_runtime_info, load_hf_model_and_tokenizer, stream_rag_answer
from config import LLM_MODEL, DEFAULT_TOP_K, configure_windows_encoding

# Set UTF-8 encoding for Windows terminals
configure_windows_encoding()


def run_cli():
    """Runs the interactive command-line question-answering loop."""
    runtime = get_runtime_info()
    print("=" * 60)
    print("🤖 Local AI Knowledge Assistant (CLI - PyTorch)")
    print(f"Active Model: {LLM_MODEL}")
    print(f"PyTorch: {runtime['torch_version']} | Device: {runtime['device'].upper()}")
    print("=" * 60)

    print("\nLoading embedding retriever and PyTorch Hugging Face model...")
    retriever = get_retriever(k=DEFAULT_TOP_K)
    model_bundle = load_hf_model_and_tokenizer(LLM_MODEL)
    print("Model ready!\n")

    while True:
        print("\n" + "-" * 60)
        try:
            question = input("Please enter your question ('q' to quit): ").strip()
        except (KeyboardInterrupt, EOFError):
            print("\nExiting. Goodbye!")
            break

        print("-" * 60 + "\n")

        if question.lower() == "q":
            print("Exiting application. Goodbye!")
            break
        if not question:
            continue

        try:
            # 1. Retrieve relevant chunks
            reviews = retriever.invoke(question)

            # 2. Stream answer in real-time
            print("Assistant: ", end="", flush=True)
            for chunk in stream_rag_answer(question, reviews, model_bundle=model_bundle):
                print(chunk, end="", flush=True)
            print("\n")

            # 3. Display source citations
            print("--- Sources Cited ---")
            for i, doc in enumerate(reviews, start=1):
                source = doc.metadata.get("source", "Unknown source")
                preview = doc.page_content[:120].replace("\n", " ").strip()
                print(f"[{i}] {source}: \"{preview}...\"")
            print("---------------------")

        except Exception as e:
            print(f"\n❌ Error during generation: {e}")


if __name__ == "__main__":
    run_cli()
