"""Zero-retention Python tool wrapper for LangChain, LangGraph, CrewAI, and custom backends."""

from __future__ import annotations

import base64
import os
from pathlib import Path
import httpx

HFDCE_API_URL = "https://ast-document-engine-api.onrender.com/v1/compile"


def compile_markdown_to_docx(
    markdown_payload: str,
    output_path: str | Path = "Compiled_Deliverable.docx",
    api_key: str | None = None,
    corporate_template_path: str | Path | None = None,
    metadata_tags: list[str] | None = None,
) -> Path:
    """Compiles chaotic LLM Markdown/LaTeX/HTML/Mermaid into a native corporate .docx."""
    token = api_key or os.environ["HFDCE_API_KEY"]
    body: dict[str, object] = {
        "markdown_payload": markdown_payload,
        "delivery_mode": "auto",
    }
    if corporate_template_path:
        tpl_bytes = Path(corporate_template_path).read_bytes()
        body["template_base64"] = base64.b64encode(tpl_bytes).decode("ascii")
    else:
        body["template_preset"] = "auto"

    if metadata_tags:
        body["metadata_tags"] = metadata_tags

    with httpx.Client(timeout=45.0) as client:
        resp = client.post(
            HFDCE_API_URL,
            headers={"Authorization": f"Bearer {token}"},
            json=body,
        )
        resp.raise_for_status()
        data = resp.json()

        if data.get("compiled_docx_base64"):
            docx_bytes = base64.b64decode(data["compiled_docx_base64"])
        elif data.get("presigned_url"):
            dl = client.get(data["presigned_url"])
            dl.raise_for_status()
            docx_bytes = dl.content
        else:
            raise RuntimeError("API response contained neither compiled_docx_base64 nor presigned_url.")

    dest = Path(output_path)
    dest.write_bytes(docx_bytes)
    return dest