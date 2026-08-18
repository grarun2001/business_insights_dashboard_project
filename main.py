from analysis import run_queries
from charts import create_charts
from insights import generate_insights


def main():

    print("=" * 60)
    print("BUSINESS INSIGHTS DASHBOARD PREP")
    print("=" * 60)

    print("\nRunning SQL Queries...")

    results = run_queries()

    print("\n")
    print("=" * 60)
    print("Creating Charts...")
    print("=" * 60)

    create_charts(results)

    generate_insights(results)

    print("\nProject completed successfully!")


if __name__ == "__main__":
    main()