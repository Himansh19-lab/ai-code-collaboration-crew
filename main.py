import argparse
from src.crew import build_crew
from src.tools.market_tool import MarketResearchTool


def extract_report(text: str) -> str:
    """Extract REPORT section from output"""
    if "### REPORT ###" in text:
        return text.split("### REPORT ###")[-1].strip()
    return text.strip()


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--query",
        type=str,
        required=True,
        help="Market research query (e.g., Bangalore real estate trends)",
    )
    parser.add_argument(
        "--save",
        action="store_true",
        help="Save the generated report",
    )

    args = parser.parse_args()

    # 🔁 Build Crew with research query
    crew = build_crew(args.query)

    result = crew.kickoff()
    output_text = result.raw

    print("\n=== FINAL MARKET RESEARCH OUTPUT ===\n")
    print(output_text)

    # 📄 Extract final report
    report = extract_report(output_text)

    # ✅ Validate report
    if len(report.strip()) > 50:
        print("\n✅ Valid report generated")

        if args.save:
            tool = MarketResearchTool()
            result = tool._run(report_content=report)

            print("\n💾 Report Saved:")
            print(result)
        else:
            print("\nℹ️ Use --save to store the report")

    else:
        print("\n❌ Invalid or empty report, skipping save")


if __name__ == "__main__":
    main()