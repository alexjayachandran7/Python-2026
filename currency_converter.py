def get_exchange_rates():
    # Exchange rates as of April 2026 (INR to target currencies)
    return {
        "USD": 0.01198,
        "EUR": 0.01106,
        "GBP": 0.00944,
        "SGD": 0.01607,
        "AED": 0.04399,
    }


def convert_inr(amount, target_currency, rates):
    rate = rates[target_currency]
    return round(amount * rate, 4)


def display_all_conversions(amount, rates):
    currency_symbols = {
        "USD": "$",
        "EUR": "€",
        "GBP": "£",
        "SGD": "S$",
        "AED": "د.إ",
    }
    print(f"\n  INR {amount:,.2f} =")
    print("-" * 35)
    for currency, rate in rates.items():
        converted = convert_inr(amount, currency, rates)
        symbol = currency_symbols[currency]
        print(f"  {currency}  {symbol} {converted:,.4f}")
    print("-" * 35)


def main():
    rates = get_exchange_rates()

    print("=" * 35)
    print("   INR Currency Converter")
    print("   INR → USD | EUR | GBP | SGD | AED")
    print("=" * 35)

    while True:
        print("\nOptions:")
        print("  1. Convert INR to all currencies")
        print("  2. Convert INR to a specific currency")
        print("  3. Exit")

        choice = input("\nEnter choice (1/2/3): ").strip()

        if choice == "1":
            try:
                amount = float(input("Enter amount in INR: ₹"))
                if amount < 0:
                    print("Amount cannot be negative.")
                    continue
                display_all_conversions(amount, rates)
            except ValueError:
                print("Invalid input. Please enter a numeric value.")

        elif choice == "2":
            print("\nAvailable currencies: USD, EUR, GBP, SGD, AED")
            target = input("Enter target currency: ").strip().upper()
            if target not in rates:
                print(f"'{target}' is not supported. Choose from: {', '.join(rates)}")
                continue
            try:
                amount = float(input(f"Enter amount in INR: ₹"))
                if amount < 0:
                    print("Amount cannot be negative.")
                    continue
                converted = convert_inr(amount, target, rates)
                currency_symbols = {"USD": "$", "EUR": "€", "GBP": "£", "SGD": "S$", "AED": "د.إ"}
                symbol = currency_symbols[target]
                print(f"\n  ₹ {amount:,.2f} = {target} {symbol} {converted:,.4f}")
            except ValueError:
                print("Invalid input. Please enter a numeric value.")

        elif choice == "3":
            print("\nGoodbye!")
            break

        else:
            print("Invalid choice. Please enter 1, 2, or 3.")


if __name__ == "__main__":
    main()
