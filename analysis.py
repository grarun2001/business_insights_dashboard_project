import pandas as pd
from database import get_connection
from queries import queries


def run_queries():

    connection = get_connection()

    results = {}

    for name, query in queries.items():

        print("\n" + "=" * 60)
        print(name)
        print("=" * 60)

        try:
            # Execute SQL query and convert result to Pandas DataFrame
            df = pd.read_sql_query(query, connection)

            # Store DataFrame
            results[name] = df

            # Display DataFrame
            print(df.to_string(index=False))

            # Export DataFrame to CSV
            file_name = (
                name.replace(" ", "_")
                .replace("-", "")
                .lower()
                + ".csv"
            )

            df.to_csv(file_name, index=False)

            print(f"\nSaved: {file_name}")

        except Exception as error:
            print(f"Error in {name}: {error}")

    connection.close()

    return results