# Make.com 3-Step Setup Guide (AI Agent -> Corporate `.docx`)

1. **Upstream LLM Module (OpenAI / Anthropic Claude / Google Gemini):** Generate your report in Markdown/LaTeX as usual.
2. **HTTP -> Make a request:**
   - **URL:** `https://ast-document-engine-api.onrender.com/v1/compile`
   - **Method:** `POST`
   - **Headers:** `Authorization` = `Bearer hf_sandbox_...` (or your `hf_startup_` / `hf_scale_` key)
   - **Body type:** `Raw` -> `JSON (application/json)`
   - **Request content:**
     ```json
     {
       "markdown_payload": "{{1.result}}",
       "template_preset": "auto",
       "delivery_mode": "base64"
     }
     ```
   - **Parse response:** `Yes`
3. **Google Drive / SharePoint / Email Attachment Module:**
   - **File Name:** `{{2.data.filename}}`
   - **Data:** `{{toBinary(2.data.compiled_docx_base64; "base64")}}`