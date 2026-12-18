# High-Fidelity Document Compilation Engine (HFDCE) — Stateless Cloud API

[![Live API Status](https://img.shields.io/badge/API_v3.1.0-LIVE_13--15ms-10b981?style=flat-square)](https://ast-document-engine-api.onrender.com/health)
[![Kernel](https://img.shields.io/badge/Kernel-Rust_PyO3_+_OOXML-3b82f6?style=flat-square)](https://ast-document-engine-api.onrender.com/docs)
[![Data Retention](https://img.shields.io/badge/Data_Retention-Zero_(Ephemeral_RAM)-8b5cf6?style=flat-square)](https://gman-hu.github.io/high-fidelity-docx-showcase/)

**Deterministic AST compilation from chaotic LLM streams—LaTeX equations, 10-column financial matrices, Mermaid/SVG diagrams, syntax-highlighted code, and stitched JSON/HTML—directly into governed Microsoft Word (`.docx`) corporate templates in 13–15 ms.**

* **Mint a Free Sandbox Key (100 Docs/Mo):** **[gman-hu.github.io/high-fidelity-docx-showcase](https://gman-hu.github.io/high-fidelity-docx-showcase/)**
* **Interactive Swagger UI (Zero Code):** **[ast-document-engine-api.onrender.com/docs](https://ast-document-engine-api.onrender.com/docs)**
* **OpenAPI 3.1 Spec (1-Click Dify / Postman Import):** **[ast-document-engine-api.onrender.com/openapi.json](https://ast-document-engine-api.onrender.com/openapi.json)**

![Compiled Word Output Preview](./docs/assets/previews/05_executive_launch_audit.png)

---

## Why Standard Markdown-to-DOCX Converters Break in Agentic Pipelines

Autonomous workflows in n8n, Make.com, LangChain, CrewAI, and Dify emit mixed delimiters that corrupt regex converters and basic template engines:

1. **Native Editable `<m:oMath>` Equations (Zero Dead Images):** Lowers `$...$`, `$$...$$`, and un-delimited LaTeX chains into native Office Math Markup Language (`<m:oMath>`) XML that opens directly inside Microsoft Word's built-in equation editor.
2. **Exact Twip Table Geometry & Auto-Landscape Islands:** Scales `<w:tblGrid>` column widths to `9,026` Portrait twips and wraps wide 8–10 column ledgers in paired `15,398`-twip Landscape `<w:sectPr>` islands while preserving headers and footers across section breaks.
3. **Zero-Hang Code Pagination & Dual-Mode Vector Packaging:** Serializes 120+ line code blocks as per-line `<w:p>` paragraphs (`xml:space="preserve"`) with VS Code Dark+ styling, and packages diagrams/SVGs with synchronized `<asvg:svgBlip>` vector + high-DPI PNG fallbacks.
4. **Governed Corporate Write-Back (`Zero Disk Writes`):** Unpacks your `.docx` template inside an ephemeral `io.BytesIO` RAM buffer, injects compiled OOXML via `sectPr.addprevious()` (`compatibilityMode=15`), and destroys the buffer immediately upon return.

---

## 30-Second Quickstart (Compile Your First `.docx`)

Generate your free **Sandbox Key** on the **[Showcase Portal](https://gman-hu.github.io/high-fidelity-docx-showcase/)**, then run either snippet below:

### macOS / Linux (`curl` + `jq`)
```bash
curl -sS -X POST "https://ast-document-engine-api.onrender.com/v1/compile" \
  -H "Authorization: Bearer hf_sandbox_YOUR_KEY_HERE" \
  -H "Content-Type: application/json" \
  -d '{
    "markdown_payload": "# Q4 AI Architecture Brief\n\n| Subsystem | Latency |\n|---|---|\n| Rust PyO3 Kernel | 15 ms |\n\n$$H(X) = -\\sum_{i=1}^{n} P(x_i) \\log_2 P(x_i)$$",
    "template_preset": "auto"
  }' | jq -r '.compiled_docx_base64' | base64 -d > Compiled_Brief.docx
```

### Windows PowerShell
```powershell
$Body = @{
    markdown_payload = "# Q4 AI Architecture Brief`n`n| Subsystem | Latency |`n|---|---|`n| Rust PyO3 Kernel | 15 ms |`n`n$$H(X) = -\sum_{i=1}^{n} P(x_i) \log_2 P(x_i)$$"
    template_preset  = "auto"
} | ConvertTo-Json

$Resp = Invoke-RestMethod -Method Post `
    -Uri "https://ast-document-engine-api.onrender.com/v1/compile" `
    -Headers @{ Authorization = "Bearer hf_sandbox_YOUR_KEY_HERE" } `
    -ContentType "application/json; charset=utf-8" `
    -Body ([System.Text.Encoding]::UTF8.GetBytes($Body))

[IO.File]::WriteAllBytes("Compiled_Brief.docx", [Convert]::FromBase64String($Resp.compiled_docx_base64))
Invoke-Item "Compiled_Brief.docx"
```

---

## API Reference (`v3.1.0`)

**Base URL:** `https://ast-document-engine-api.onrender.com`  
**Authentication:** `Authorization: Bearer <YOUR_API_KEY>` (or `X-API-Key: <YOUR_API_KEY>`)

### Endpoints
| Method & Path | Purpose |
| :--- | :--- |
| `POST /v1/compile` | Compiles raw chaotic Markdown, LaTeX, HTML, code, and diagrams into a governed `.docx`. |
| `POST /v1/compile-ast` | Compiles a pre-validated `SemanticDocumentNode` JSON AST directly into `.docx`. |
| `POST /v1/decompile-ast` | Parses raw LLM output into our typed semantic AST JSON for inspection or transformation. |
| `GET /health` | Zero-auth readiness probe returning `status`, `kernel` (`rust-pyo3`), and active `commit`. |

### `POST /v1/compile` Request Body
| Field | Type | Required | Description |
| :--- | :--- | :--- | :--- |
| `markdown_payload` | `string` | **Yes** | Raw LLM output (Markdown, `$`/`$$` LaTeX, HTML tags, code fences, Mermaid/SVG, or stitched JSON). |
| `template_base64` | `string \| null` | No* | Base64-encoded corporate `.docx` template for governed brand write-back. |
| `template_preset` | `string \| null` | No* | Set `"auto"` for sub-ms domain preset routing (e.g., `executive_brief`) when omitting `template_base64`. |
| `use_default_template_fallback` | `boolean` | No | Synthesizes a clean Word 2013+ (`compatibilityMode=15`) A4 template in RAM if no template is supplied. |
| `delivery_mode` | `string` | No | `"auto"` (default: inline Base64 <= 4.5 MB, 5-min S3 URL > 4.5 MB), `"base64"`, or `"presigned_url"`. |
| `metadata_tags` | `string[] \| null` | No | Injects custom `<cp:keywords>` metadata into `docProps/core.xml` for SharePoint/DMS indexing. |
| `visual_healing_mode` | `string` | No | Controls deterministic wireframe slates vs. generative visual asset healing on missing media refs. |

### Response JSON & Telemetry Headers
```json
{
  "filename": "Q4_AI_Architecture_Brief.docx",
  "compiled_docx_base64": "UEsDBBQAAAAIA...",
  "presigned_url": null,
  "expires_in_seconds": null,
  "warnings": []
}
```

Every response also emits deterministic audit headers: `X-API-Tier`, `X-Quota-Remaining`, `X-AST-Kernel` (`rust-pyo3`), `X-AST-Compile-Ms`, `X-AST-Cache-Hit-Ratio`, `X-AST-Conservation-Score`, and `X-Template-Preset-Selected`.

---

## Download & Inspect: 5 Stress-Test Proof Pairs (`samples/`)

Download the raw LLM `.txt` input and open the compiled `.docx` directly in Microsoft Word, LibreOffice, or Google Docs:

| Proof Pair | Stress-Test Vector | Raw LLM Input | Compiled Word Binary |
| :--- | :--- | :--- | :--- |
| **01. Academic STEM** | Kohn-Sham DFT LaTeX, 10 `<svg>` vector plates, 8-col game-theory matrix | [`input_raw_llm.txt`](./samples/01_academic_stem/input_raw_llm.txt) | [**Download `.docx`**](./samples/01_academic_stem/01_academic_stem_compiled.docx) |
| **02. Enterprise CRM Ledger** | In-cell `\sum` LTV formulas, HTML status pills, Mermaid/SVG diagrams | [`input_raw_llm.txt`](./samples/02_financial_crm_ledger/input_raw_llm.txt) | [**Download `.docx`**](./samples/02_financial_crm_ledger/02_financial_crm_ledger_compiled.docx) |
| **03. Multi-Envelope E-Commerce** | Stitched multi-JSON envelopes + inline HTML `<span>` styling | [`input_raw_llm.txt`](./samples/03_ecommerce_multi_envelope/input_raw_llm.txt) | [**Download `.docx`**](./samples/03_ecommerce_multi_envelope/03_ecommerce_multi_envelope_compiled.docx) |
| **04. Game Studio Architecture** | 120+ line HLSL/C++ blocks, 10-col Landscape ledger, `192.168.x.x` SSRF traps | [`input_raw_llm.txt`](./samples/04_game_architecture_chronos/input_raw_llm.txt) | [**Download `.docx`**](./samples/04_game_architecture_chronos/04_game_architecture_chronos_compiled.docx) |
| **05. Executive Launch Brief** | 15 ms `executive_brief` preset router, running headers, Shannon `<m:oMath>` | [`input_raw_llm.txt`](./samples/05_executive_launch_audit/input_raw_llm.txt) | [**Download `.docx`**](./samples/05_executive_launch_audit/05_executive_launch_audit_compiled.docx) |

---

## Zero-Install Workflow Connectors (`integrations/`)

* **n8n (Cloud & Self-Hosted):** Import [`integrations/n8n_http_zero_install_workflow.json`](./integrations/n8n_http_zero_install_workflow.json)
* **Python / LangChain / CrewAI:** Copy [`integrations/langchain_crewai_tool.py`](./integrations/langchain_crewai_tool.py)
* **Make.com:** Follow [`integrations/make_blueprint_guide.md`](./integrations/make_blueprint_guide.md)
* **AI Coding Agents (`SKILL.md` — Claude Code, Cursor, Gemini CLI & Codex):** Install [`high-fidelity-docx-skill`](https://github.com/Gman-hu/high-fidelity-docx-skill) for zero-dependency Markdown, LaTeX, and Mermaid-to-Word compilation directly from your agent workspace

---

## Security & Zero-Retention Guarantees

* **Zero Disk Persistence:** Templates and outputs execute strictly inside `io.BytesIO` memory buffers and are garbage-collected immediately after serialization.
* **Sub-Millisecond SSRF Blocking:** Internal/private IP ranges (`127.0.0.0/8`, `10.0.0.0/8`, `192.168.0.0/16`, cloud metadata endpoints) are rejected before socket open and replaced with clean wireframe slates.
* **Auto-Expiring Ephemeral S3 Delivery:** Payloads exceeding 4.5 MB stream via 300-second pre-signed S3 URLs backed by strict bucket lifecycle deletion.

---

## Commercial Tiers ("Game Demo" Pricing)

Every Sandbox key unlocks **100% of our AST compilation moats** so you can verify output quality with your stakeholders before paying a cent. Upgrading removes the footer watermark immediately:

| Tier | Price | Monthly Quota | Included Capabilities |
| :--- | :--- | :--- | :--- |
| **Sandbox** | **$0 / mo** | **100 docs / mo** | 100% of AST features (`<m:oMath>`, Landscape table scaling, corporate template write-back, diagrams). Stamps *"Generated by High-Fidelity Engine"* in page footer. |
| **Startup** | **$19 / mo** | **3,000 docs / mo** | **Removes footer watermark.** Full corporate template write-back, OMML math, geometric tables, and multimodal rendering (`~$0.006/doc`). |
| **Scale** | **$49 / mo** | **10,000 docs / mo** | Everything in Startup + **5-minute ephemeral S3 pre-signed URLs** (>4.5 MB reports), custom `docProps/core.xml` metadata tags, and priority support. |

**[Mint Your Instant Sandbox Key or Upgrade ->](https://gman-hu.github.io/high-fidelity-docx-showcase/)**


<!-- HFDCE-N8N-SHOWCASE:START -->
---

## Official n8n Community Node & Enterprise v2 Workflow Catalog

Launch our official published template on **n8n.io**, import zero-install **Universal Cloud JSONs** directly into **n8n Cloud**, or install **`n8n-nodes-high-fidelity-docx`** (`v0.1.1`, `usableAsTool: true` for AI Agents) on self-hosted n8n:

- **Official n8n Workflow Catalog (Published):** [https://n8n.io/workflows/24768](https://n8n.io/workflows/24768)
- **npm Package (`v0.1.1`, Sigstore Provenance Verified):** [https://www.npmjs.com/package/n8n-nodes-high-fidelity-docx](https://www.npmjs.com/package/n8n-nodes-high-fidelity-docx)
- **Connector Source & Canvas Screenshots:** [https://github.com/Gman-hu/n8n-nodes-high-fidelity-docx/tree/main/examples](https://github.com/Gman-hu/n8n-nodes-high-fidelity-docx/tree/main/examples)
- **Cloneable `v2` Enterprise Workflow JSONs (Cloud & Native Editions):**
  1. **Weekly AI Competitor Brief (`20` / `19` Nodes · Live on n8n.io):** [n8n.io Page](https://n8n.io/workflows/24768) | [Cloud JSON](./docs/workflows/01_monday_competitor_brief_docx.json) | [Native Node JSON](./docs/workflows/01_monday_competitor_brief_native.json)
  2. **Deal Desk NDA & DNS/DMARC OSINT Triage (`49` / `48` Nodes):** [Cloud JSON](./docs/workflows/02_client_intake_nda_risk_docx.json) | [Native Node JSON](./docs/workflows/02_client_intake_nda_risk_native.json)
  3. **Multi-Currency FinOps & SOX Landscape Audit (`39` / `36` Nodes):** [Cloud JSON](./docs/workflows/03_financial_audit_mermaid_ledger_docx.json) | [Native Node JSON](./docs/workflows/03_financial_audit_mermaid_ledger_native.json)
<!-- HFDCE-N8N-SHOWCASE:END -->
