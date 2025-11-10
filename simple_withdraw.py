class InsufficientFundsError(Exception):
    """Raised when a withdrawal amount exceeds the available balance."""
    pass


def withdraw(balance, amount):
    """Withdraw `amount` from `balance` and return the new balance.

    Raises:
        InsufficientFundsError: if amount > balance
        ValueError: if amount is negative
    """
    if amount < 0:
        raise ValueError("Amount cannot be negative")
    if amount > balance:
        raise InsufficientFundsError("Insufficient funds")
    return balance - amount


if __name__ == "__main__":
    # Successful withdrawal
    try:
        balance = 100
        balance = withdraw(balance, 30)
        print(f"Withdrawal successful. New balance: {balance}")
    except InsufficientFundsError as e:
        print("Cannot withdraw:", e)
    except ValueError as e:
        print("Invalid amount:", e)

    # Failing withdrawal (insufficient funds)
    try:
        withdraw(50, 80)
    except InsufficientFundsError:
        print("Cannot complete withdrawal: your account balance is too low.")
    except ValueError as e:
        print("Invalid amount:", e)     
