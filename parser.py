# parser.py
# This file defines the expected output structure using Pydantic.
# Pydantic makes sure the AI response has the right fields and data types.

from pydantic import BaseModel, field_validator
from typing import Literal
import json
import re


class ComplaintAnalysis(BaseModel):
    """
    This is our Output Schema — the exact shape of data we expect from the AI.
    Each field is validated automatically by Pydantic.
    """
    complaint_category: str
    severity: Literal["High", "Medium", "Low"]   # Only these 3 values are allowed
    root_issue: str
    recommended_action: str

    @field_validator("complaint_category", "root_issue", "recommended_action")
    @classmethod
    def must_not_be_empty(cls, v):
        if not v or not v.strip():
            raise ValueError("Field must not be empty")
        return v.strip()


def parse_response(raw_response: str) -> ComplaintAnalysis:
    """
    Takes the raw text response from the AI and converts it into
    a validated ComplaintAnalysis object.

    Steps:
    1. Extract the JSON block from the response
    2. Parse it into a Python dict
    3. Validate it using Pydantic
    """
    # Step 1: Try to extract JSON even if AI added extra text around it
    json_match = re.search(r'\{.*\}', raw_response, re.DOTALL)
    if not json_match:
        raise ValueError("No JSON found in the model response. Raw response:\n" + raw_response)

    json_str = json_match.group()

    # Step 2: Convert JSON string to Python dictionary
    try:
        data_dict = json.loads(json_str)
    except json.JSONDecodeError as e:
        raise ValueError(f"Failed to parse JSON: {e}\nRaw JSON string:\n{json_str}")

    # Step 3: Validate using our Pydantic model
    return ComplaintAnalysis(**data_dict)
