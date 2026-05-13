from Account import Account

class SavingsAccount(Account):
    def __init__(self, owner, balance=0, interest_rate=0.05, withdraw_limit=100):
        super().__init__(owner, balance)
        self.interest_rate = interest_rate
        self.withdraw_limit = withdraw_limit

    def apply_interest(self):
        interest = self.get_balance() * self.interest_rate
        self.deposit(interest)
        print(f"Interest of ${interest} applied. ")

    def withdraw(self, amount):
        if amount > self.withdraw_limit:
            print(f"Withdrawal denied: Amount ${amount} exceeds limit of ${self.withdraw_limit}")
        else:
            super().withdraw(amount)

print("--- Savings Account ---")
saving = SavingsAccount("Alice", 1500)
saving.apply_interest()

print("\n--- Testing Withdrawal Limit ($100) ---")
print("Attempting to withdraw $50 (under limit):")
saving.withdraw(50)

print("\nAttempting to withdraw $150 (over limit):")
saving.withdraw(150)

print(f"\nFinal Balance: {saving.get_balance()}")
