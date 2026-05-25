import sys
import requests

def main():

    try:
        num_to_convert = float(sys.argv[1])
    except IndexError:
         sys.exit("Missing command-line argument")
    except ValueError:
        sys.exit("Command-line argument is not a number")


    try:
        response = requests.get("https://rest.coincap.io/v3/assets/bitcoin?apiKey=82285f7c682db354ed8333ad5a33af823a6e7e28858cdf06aa32818863cf6981")

        response.raise_for_status() #error code handling

    except requests.RequestException:
        print("Couldn't complete request!")
        return

    coincap = response.json()
    dataset = coincap["data"]

    exchange_rate = float(dataset["priceUsd"])

    value = num_to_convert * exchange_rate
    print(f"${value:,.4f}")

main()
