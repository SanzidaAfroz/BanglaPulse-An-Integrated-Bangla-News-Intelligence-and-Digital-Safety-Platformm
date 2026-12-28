
import json

from src.llm.data_summaries import get_news_trends_summary


print("=" * 55)
print("BANGLAPULSE NEWS TRENDS SUMMARY TEST")
print("=" * 55)

try:
    summary = get_news_trends_summary()

    print("\nNews Trends Summary:\n")

    print(
        json.dumps(
            summary,
            ensure_ascii=False,
            indent=4
        )
    )

    print("\nSummary generated successfully!")

except Exception as error:
    print(f"\nError: {error}")
