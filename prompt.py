# prompt.py
# This file contains the Prompt Template for our Complaint Analyzer.
# A prompt template is a reusable structure that tells the AI exactly what to do.

COMPLAINT_PROMPT_TEMPLATE = """
You are a professional customer service analyst. Your job is to analyze customer complaints carefully.

Read the complaint below and return a structured JSON response. Follow these rules strictly:
- Only use information present in the complaint text.
- Do NOT invent or exaggerate any facts.
- Keep the tone neutral and professional.

Complaint:
{complaint_text}

Return ONLY a valid JSON object in this exact format (no extra text, no markdown):
{{
  "complaint_category": "<category of complaint, e.g. Delivery Service, Billing, Product Quality>",
  "severity": "<High / Medium / Low>",
  "root_issue": "<one clear sentence describing the core problem from the complaint>",
  "recommended_action": "<one clear sentence on what the business should do next>"
}}

Severity Guide:
- High: Financial loss, safety issue, or major service failure
- Medium: Noticeable inconvenience but no financial loss
- Low: Minor issue or slight dissatisfaction
"""


def build_prompt(complaint_text: str) -> str:
    """
    Takes a complaint string and fills it into the prompt template.
    Returns the complete prompt ready to send to the AI model.
    """
    return COMPLAINT_PROMPT_TEMPLATE.format(complaint_text=complaint_text)
