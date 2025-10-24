def parse_account_number(account_number):

    region_code = account_number[0:3]  
    branch_code = account_number[3:5]   
    customer_number = account_number[5:]

    return region_code, branch_code, customer_number

account = "NYC1045689"

region, branch, customer = parse_account_number(account)

print("Full Account Number:", account)
print("Region Code:", region)
print("Branch Code:", branch)
print("Customer Number:", customer)
