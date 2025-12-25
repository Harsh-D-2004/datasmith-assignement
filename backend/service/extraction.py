import os
import whisper
from typing import List, Union
from fastapi import UploadFile
from langchain_core.documents import Document
from langchain_community.document_loaders import (
    PyPDFLoader,
    UnstructuredImageLoader,
    TextLoader,
    YoutubeLoader,
    UnstructuredPDFLoader
)

def convert_any_input_to_text(input_source: Union[str, os.PathLike]) -> str:
    print(f"[extract] Converting input: {input_source}")
    documents = []
    source = str(input_source)

    if source.startswith("http") and "youtube.com" in source:
        loader = YoutubeLoader.from_youtube_url(source, add_video_info=False)
        documents = loader.load()

    elif source.lower().endswith(".pdf"):
        try:
            loader = PyPDFLoader(source)
            documents = loader.load()
        except Exception:
            loader = UnstructuredPDFLoader(source)
            documents = loader.load()

    elif source.lower().endswith((".png", ".jpg", ".jpeg")):
        loader = UnstructuredImageLoader(source)
        documents = loader.load()

    elif source.lower().endswith((".mp3", ".wav", ".m4a")):
        model = whisper.load_model("base", device="cpu")
        result = model.transcribe(source)
        documents = [Document(page_content=result["text"])]

    elif source.lower().endswith(".txt"):
        loader = TextLoader(source)
        documents = loader.load()

    else:
        raise ValueError("Unsupported input type")

    final_text = "\n\n".join(
        doc.page_content.strip() for doc in documents if doc.page_content
    )

    print("[extract] Extraction complete")
    return final_text


def extract_files_to_text(files: List[UploadFile]) -> str:
    print(f"[extract] Processing {len(files)} files")
    extracted_texts = []

    for file in files:
        temp_path = f"temp_{file.filename}"
        with open(temp_path, "wb") as f:
            f.write(file.file.read())

        extracted_texts.append(convert_any_input_to_text(temp_path))
        os.remove(temp_path)

    return "\n\n".join(extracted_texts)
