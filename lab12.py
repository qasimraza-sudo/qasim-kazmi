class Customer:
    def __init__(self, name, account_number, balance, age):
        self.name = name
        self.account_number = account_number
        self.balance = balance
        self.age = age


class LoanApplication:
    def __init__(self, customer, loan):
        self.customer = customer
        self.loan = loan

    def validate(self):
        if self.loan < 0:
            raise NegativeLoanAmountException("Loan amount must be positive.")

        if self.customer.age < 18:
            raise InvalidAgeException("Customer must be at least 18 years old.")

        if self.loan > 2 * self.customer.balance:
            raise LoanLimitExceededException("Loan amount cannot exceed twice the customer's balance.")
        

class InvalidAgeException(Exception):
    pass
class NegativeLoanAmountException(Exception):
    pass
class LoanLimitExceededException(Exception):
    pass

# Example 1   :   (Customer 1: Alice (Balance: $5000, Age: 25) applies for a loan of $9000 → Loan)
customer1 = Customer("Alice" , "123456" , 5000 , 25)
loan1 = 9000
application1 = LoanApplication(customer1, loan1)

try:
    application1.validate()
    print("Loan is approved for Alice.")
except (InvalidAgeException, NegativeLoanAmountException, LoanLimitExceededException) as e:
    print("Loan is denied for Alice: " , e)
# Example 2   :   (Customer 2: Bob (Balance: $3000, Age: 17) applies for a loan of $4000 →)
Customer2 = Customer("bob" , "1234567" , 3000 , 17)
loan2 = 4000
application2 = LoanApplication(Customer2 , loan2)

try:
    application2.validate()
    print("loan is approved for bob")
except (InvalidAgeException , NegativeLoanAmountException , LoanLimitExceededException) as a:
    print("loan is not approved for bob : " , a)

# Example 3   :   (Customer 3: Charlie (Balance: $2000, Age: 30) applies for a loan of $5000 →)
Customer3 = Customer("Charlie" , "12234455" , 2000 , 30)
loan3 = 5000
application3 = LoanApplication(Customer3 , loan3)

try:
    application3.validate()
    print("loan is approved for charlie ")
except  (InvalidAgeException , NegativeLoanAmountException , LoanLimitExceededException) as b :
    print("loan is not approved for charlie : " , b)

# Example 4    :    (Customer 4: David (Balance: $7000, Age: 40) applies for a loan of -1000)
Customer4 = Customer("David" , "99887766" , 7000 , 40)
loan4 = -1000
application4 = LoanApplication(Customer4 , loan4)

try:
    application4.validate()
    print("loan is approved for David ")
except  (InvalidAgeException , NegativeLoanAmountException , LoanLimitExceededException) as c :
    print("loan is not approved for David : " , c)