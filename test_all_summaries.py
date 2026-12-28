
import json

from src.llm.data_summaries import (
    get_news_trends_summary,
    get_banglatruth_summary,
    get_banglasafe_summary
)


print("=" * 60)
print("BANGLAPULSE COMPLETE DATA SUMMARY TEST")
print("=" * 60)


summaries = {
    "News Trends": get_news_trends_summary(),
    "BanglaTruth": get_banglatruth_summary(),
    "BanglaSafe": get_banglasafe_summary()
}


for module_name, summary in summaries.items():

    print(f"\n{'=' * 60}")
    print(module_name.upper())
    print("=" * 60)

    print(
        json.dumps(
            summary,
            ensure_ascii=False,
            indent=4
        )
    )


print("\nAll three module summaries generated successfully!")
