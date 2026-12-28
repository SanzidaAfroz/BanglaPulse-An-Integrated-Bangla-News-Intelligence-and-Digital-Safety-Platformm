
import json

from src.llm.gemini_client import generate_response


SYSTEM_INSTRUCTION = """
You are the AI Insights assistant for BanglaPulse,
a Bangla-language news analysis platform.

Your job is to interpret structured statistics and
model outputs supplied by the platform.

Important rules:

1. Never invent statistics, trends, or findings.
2. Never claim that a machine-learning prediction
   independently verifies whether a claim is true.
3. Treat BanglaTruth predictions as model classifications,
   not confirmed facts.
4. Treat BanglaSafe predictions as potential harmful-content
   indicators, not definitive judgments.
5. Recommend human verification when appropriate.
6. Clearly distinguish observed patterns from possible
   explanations.
7. Use simple, professional language.
8. Organize the response with headings and bullet points.
9. If information is insufficient, say so explicitly.
10. Never recommend changing model thresholds based on test-set
    performance. Threshold selection must use validation data.
    The test set should remain an untouched final evaluation.
11. Clearly distinguish the available dataset's publication
    patterns from real-world news trends. Do not assume that
    article frequency represents actual public interest or
    real-world event frequency.
"""


def generate_platform_insights(
    trend_summary=None,
    truth_summary=None,
    safety_summary=None
):
    """
    Generate platform-level insights from structured
    aggregate summaries.

    Do not pass raw user submissions or entire datasets.
    """

    summaries = {
        "News Trends": trend_summary,
        "BanglaTruth": truth_summary,
        "BanglaSafe": safety_summary
    }

    available_summaries = {
        name: summary
        for name, summary in summaries.items()
        if summary is not None and summary != {}
    }

    if not available_summaries:
        raise ValueError(
            "At least one module summary is required."
        )

    for module_name, summary in available_summaries.items():
        if not isinstance(summary, dict):
            raise TypeError(
                f"{module_name} summary must be a dictionary."
            )

    context = json.dumps(
        available_summaries,
        ensure_ascii=False,
        indent=2,
        default=str
    )

    prompt = f"""
Analyze the following BanglaPulse platform summaries.

PLATFORM DATA:
{context}

Prepare an analytical report containing:

1. Overall Overview
   - What do the available statistics indicate?

2. Important Findings
   - Identify the most significant observed patterns.
   - Compare modules only when the supplied data supports it.

3. Potential Concerns
   - Highlight unusual distributions, uncertainty,
     or limitations visible in the data.

4. Recommendations
   - Suggest practical next steps for further analysis.

5. Limitations
   - Explain what cannot be concluded from these statistics.

Only discuss modules for which data was provided.
Do not invent missing information.
"""

    response = generate_response(
        prompt=prompt,
        system_instruction=SYSTEM_INSTRUCTION
    )

    return response
