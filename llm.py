import threading
from typing import Iterator
import torch
from transformers import AutoModelForCausalLM, AutoTokenizer, TextIteratorStreamer

from config import LLM_MODEL, MAX_NEW_TOKENS, TEMPERATURE


def get_torch_device() -> str:
    """Returns 'cuda' when an NVIDIA GPU is available, otherwise 'cpu'."""
    return "cuda" if torch.cuda.is_available() else "cpu"


def get_runtime_info() -> dict:
    """Returns PyTorch runtime metadata for status displays."""
    cuda_ok = torch.cuda.is_available()
    return {
        "device": "cuda" if cuda_ok else "cpu",
        "torch_version": torch.__version__,
        "cuda_available": cuda_ok,
        "gpu_name": torch.cuda.get_device_name(0) if cuda_ok else None,
    }


def load_hf_model_and_tokenizer(model_name: str = LLM_MODEL):
    """Loads a Hugging Face causal LM and tokenizer onto the active PyTorch device."""
    device = get_torch_device()
    dtype = torch.float16 if device == "cuda" else torch.float32

    tokenizer = AutoTokenizer.from_pretrained(model_name)
    model = AutoModelForCausalLM.from_pretrained(
        model_name,
        dtype=dtype,
    )
    model.to(device)
    model.eval()
    return tokenizer, model, device


def format_rag_messages(question: str, docs: list) -> list[dict]:
    """Formats retrieved LangChain documents and user question into chat messages."""
    context_parts = []
    for i, doc in enumerate(docs, start=1):
        source = doc.metadata.get("source", "Unknown")
        context_parts.append(f"[{i}] ({source})\n{doc.page_content}")
    context_text = "\n\n".join(context_parts) if context_parts else "No relevant documents found."

    return [
        {
            "role": "system",
            "content": (
                "You are an expert assistant answering questions based strictly on the provided context. "
                "If the context does not contain the answer, clearly say so."
            ),
        },
        {
            "role": "user",
            "content": f"Context:\n{context_text}\n\nQuestion:\n{question}",
        },
    ]


def stream_rag_answer(
    question: str,
    docs: list,
    model_bundle=None,
    model_name: str = LLM_MODEL,
) -> Iterator[str]:
    """Streams an answer token-by-token using PyTorch and Hugging Face TextIteratorStreamer."""
    if model_bundle is None:
        model_bundle = load_hf_model_and_tokenizer(model_name)

    tokenizer, model, device = model_bundle
    messages = format_rag_messages(question, docs)

    prompt_text = tokenizer.apply_chat_template(
        messages,
        tokenize=False,
        add_generation_prompt=True,
    )
    inputs = tokenizer(prompt_text, return_tensors="pt").to(device)

    streamer = TextIteratorStreamer(
        tokenizer,
        skip_prompt=True,
        skip_special_tokens=True,
    )

    gen_kwargs = {
        **inputs,
        "streamer": streamer,
        "max_new_tokens": MAX_NEW_TOKENS,
        "do_sample": TEMPERATURE > 0,
        "pad_token_id": tokenizer.eos_token_id,
    }
    if TEMPERATURE > 0:
        gen_kwargs["temperature"] = TEMPERATURE

    thread_error: list[BaseException] = []

    def _run_generate():
        try:
            with torch.no_grad():
                model.generate(**gen_kwargs)
        except BaseException as exc:
            thread_error.append(exc)
            streamer.end()

    worker = threading.Thread(target=_run_generate, daemon=True)
    worker.start()

    for token_text in streamer:
        if token_text:
            yield token_text

    worker.join()
    if thread_error:
        raise thread_error[0]
