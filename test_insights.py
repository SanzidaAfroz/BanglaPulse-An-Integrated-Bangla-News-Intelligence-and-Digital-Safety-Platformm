
from src.llm.data_summaries import (
    get_news_trends_summary,
    get_banglatruth_summary,
    get_banglasafe_summary
)

from src.llm.insights import generate_platform_insights


print("=" * 60)
print("BANGLAPULSE AI INSIGHTS TEST")
print("=" * 60)

try:
    print("\nCollecting module summaries...")

    trend_summary = get_news_trends_summary()
    truth_summary = get_banglatruth_summary()
    safety_summary = get_banglasafe_summary()

    print("All summaries collected successfully.")

    print("\nGenerating AI Insights with Gemini...")
    
    report = generate_platform_insights(
        trend_summary=trend_summary,
        truth_summary=truth_summary,
        safety_summary=safety_summary
    )

    print("\n" + "=" * 60)
    print("BANGLAPULSE AI ANALYTICAL REPORT")
    print("=" * 60)

    print(report)

    print("\n" + "=" * 60)
    print("AI INSIGHTS TEST COMPLETED SUCCESSFULLY!")
    print("=" * 60)

except Exception as error:
    print("\nAI INSIGHTS TEST FAILED")
    print(f"Error: {error}")
