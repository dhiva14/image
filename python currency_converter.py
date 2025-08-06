import requests
import os

# Optional: use .env for storing API key securely (you can skip if testing)
# os.environ['EXCHANGE_API_KEY'] = 'YOUR_API_KEY_HERE'
API_KEY = os.getenv('EXCHANGE_API_KEY', 'YOUR_API_KEY_HERE')  # Replace with your actual key

def fetch_exchange_rates(base_currency):
    """
    Fetch the exchange rates for the given base currency.
    """
    url = f"https://v6.exchangerate-api.com/v6/{API_KEY}/latest/{base_currency.upper()}"
    try:
        response = requests.get(url)
        response.raise_for_status()
        data = response.json()
        if data['result'] != 'success':
            print("❌ API error:", data.get("error-type", "Unknown error"))
            return None
        return data['conversion_rates']
    except requests.exceptions.RequestException as e:
        print(f"❌ Network error: {e}")
        return None

def convert_currency(amount, from_currency, to_currency, rates):
    """
    Convert the given amount using fetched rates.
    """
    rate = rates.get(to_currency.upper())
    if rate:
        return amount * rate
    else:
        print(f"❌ Target currency '{to_currency}' not found.")
        return None

def show_supported_currencies(rates):
    """
    Display supported currency codes.
    """
    print("\nSupported currencies:")
    print(", ".join(sorted(rates.keys())))

def main():
    print("🌍 Welcome to the Real-Time Currency Converter 🌍")
    while True:
        try:
            amount = float(input("\nEnter amount to convert: "))
        except ValueError:
            print("❌ Please enter a valid numeric amount.")
            continue

        from_currency = input("Convert from (e.g., USD): ").strip().upper()
        to_currency = input("Convert to (e.g., INR): ").strip().upper()

        rates = fetch_exchange_rates(from_currency)
        if not rates:
            continue

        if to_currency not in rates:
            print(f"⚠ '{to_currency}' not supported. Would you like to see supported currencies? (yes/no)")
            if input("→ ").strip().lower() == 'yes':
                show_supported_currencies(rates)
            continue

        result = convert_currency(amount, from_currency, to_currency, rates)
        if result is not None:
            print(f"\n✅ Converted Amount: {result:.2f} {to_currency}")

        again = input("\n🔁 Do you want to convert another amount? (yes/no): ").strip().lower()
        if again != 'yes':
            print("👋 Thank you for using the converter. Goodbye!")
            break

if _name_ == "_main_":
    main()
