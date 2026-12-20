
# Customer Support Assistant

import json
from pathlib import Path

from bot import get_response


# مسیر فایل FAQ
BASE_DIR = Path(__file__).resolve().parent
FAQ_FILE = BASE_DIR / "faq.json"


# بارگذاری اطلاعات FAQ
def load_faq():
    try:
        with open(FAQ_FILE, "r", encoding="utf-8") as file:
            data = json.load(file)

        if not isinstance(data, dict):
            print("Error: FAQ file must contain a JSON object.")
            return None

        required_keys = [
            "price",
            "shipping",
            "support",
            "installment",
            "return",
            "warranty",
            "cash_on_delivery"
        ]

        for key in required_keys:
            if key not in data or not isinstance(data[key], str):
                print(f"Error: FAQ key '{key}' is missing or invalid.")
                return None

        return data

    except FileNotFoundError:
        print("Error: faq.json file was not found.")
        return None

    except json.JSONDecodeError:
        print("Error: faq.json contains invalid JSON.")
        return None

    except OSError as error:
        print(f"Error reading FAQ file: {error}")
        return None


# اجرای برنامه
def main():

    faq = load_faq()

    if faq is None:
        print("Program stopped because FAQ could not be loaded.")
        return

    print("Customer Support Assistant is ready!")

    while True:

        user_message = input("You: ")

        if user_message.strip().lower() == "exit":
            print("Goodbye!")
            break

        response = get_response(user_message, faq)

        print("Bot:", response)


if __name__ == "__main__":
    main()
