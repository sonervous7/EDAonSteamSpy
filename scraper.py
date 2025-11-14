import requests
import pandas as pd
import os

BASE_URL = "https://steamspy.com/api.php"

def fetch_data():
    params = {"request": "all"}

    try:
        response = requests.get(BASE_URL, params=params)
        response.raise_for_status()
        data = response.json()
        return data
    except requests.exceptions.HTTPError as e:
        print(f"Error HTTP: {e}")
        return None
    except requests.exceptions.ConnectionError as e:
        print(f"Different request error: {e}")
        return None


def main():
    data = fetch_data()
    if data is None:
        return

    df = pd.DataFrame.from_dict(data, orient="index")

    output_path = os.path.join("data", "games.csv")
    df.to_csv(output_path, index=False)
    print(f"Wrote to {output_path}")

if __name__ == "__main__":
    main()

