def calculate_emi(principal, monthly_rate, months):
    """
    Calculate EMI using the formula:
    EMI = P * R * (1 + R)^N / ((1 + R)^N - 1)
    """
    if monthly_rate == 0:
        return principal / months

    emi = (
        principal
        * monthly_rate
        * (1 + monthly_rate) ** months
        / ((1 + monthly_rate) ** months - 1)
    )
    return emi


def get_user_input():
    try:
        principal = float(input("Enter loan amount: "))
        annual_rate = float(input("Enter annual interest rate (%): "))
        months = int(input("Enter loan tenure (months): "))

        if principal <= 0 or annual_rate < 0 or months <= 0:
            raise ValueError("Values must be positive.")

        monthly_rate = annual_rate / 100 / 12
        return principal, monthly_rate, months

    except ValueError as error:
        print(f"Invalid input: {error}")
        return None


def main():
    user_data = get_user_input()
    if not user_data:
        return

    principal, monthly_rate, months = user_data
    emi = calculate_emi(principal, monthly_rate, months)

    print(f"\nYour monthly EMI is: {emi:.2f}")


if __name__ == "__main__":
    main()
