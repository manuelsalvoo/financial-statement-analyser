
# Financial Statement Analyzer Inputs and Calculus

# Imported
from math import isclose

# ==============================
# Company Information
# ==============================

company_name = input("Enter Company Name: ")

valid = False
while not valid:
    try:
        fiscal_year = int(input("Enter Fiscal Year: "))
        if fiscal_year > 0:
            valid = True
        else:
            print("Invalid input, year must be positive.")
    except ValueError:
        print("Invalid input, please enter a whole number.")


print(f"\nCompany: {company_name}")
print(f"Fiscal Year: {fiscal_year}")

# ==============================
# Income Statement
# ==============================

# Turnover
valid = False
while not valid:
    try:
        turnover = float(input("Enter Turnover: "))
        if turnover >= 0:
            valid = True
        else:
            print("Invalid input, Turnover cannot be negative.")
    except ValueError:
        print("Invalid input, please enter a number.")


# Cost of Goods Sold
valid = False
while not valid:
    try:
        cos = float(input("Enter Cost of Goods (Use -): "))
        if cos <= 0:
            valid = True
        else:
            print("Invalid input, Try again using '-'.")
    except ValueError:
        print("Invalid input, please enter a number.")


# Operating Expenses
valid = False
while not valid:
    try:
        expenses = float(input("Enter Total Expenses (Use -): "))
        if expenses <= 0:
            valid = True
        else:
            print("Invalid input, Try again using '-'.")
    except ValueError:
        print("Invalid input, please enter a number.")


# Interest Expense
valid = False
while not valid:
    try:
        interests = float(input("Enter Interest Expense (Use -): "))
        if interests <= 0:
            valid = True
        else:
            print("Invalid input, Try again using '-'.")
    except ValueError:
        print("Invalid input, please enter a number.")


# Tax Expense
valid = False
while not valid:
    try:
        tax = float(input("Enter Tax Expense (Use -): "))
        if tax <= 0:
            valid = True
        else:
            print("Invalid input, Try again using '-'.")
    except ValueError:
        print("Invalid input, please enter a number.")


# Income Statement Calculations
gross_profit = turnover + cos
operating_profit = gross_profit + expenses
final_profit_loss = operating_profit + interests + tax


# Income Statement Output
print("\n--- Income Statement ---")
print(f"Gross Profit: €{gross_profit:.2f}")
print(f"Operating Profit: €{operating_profit:.2f}")
print(f"Net Profit/Loss: €{final_profit_loss:.2f}")


# ==============================
# Balance Sheet
# ==============================

# Current Assets
valid = False
while not valid:
    try:
        curr_assets = float(input("Enter Total Current Assets: "))
        if curr_assets >= 0:
            valid = True
        else:
            print("Invalid input, Assets cannot be negative.")
    except ValueError:
        print("Invalid input, please enter a number.")


# Non-Current Assets
valid = False
while not valid:
    try:
        nonc_assets = float(input("Enter Total Non-Current Assets: "))
        if nonc_assets >= 0:
            valid = True
        else:
            print("Invalid input, Assets cannot be negative.")
    except ValueError:
        print("Invalid input, please enter a number.")


# Current Liabilities
valid = False
while not valid:
    try:
        curr_liabilities = float(
            input("Enter Total Current Liabilities (Use -): ")
        )
        if curr_liabilities <= 0:
            valid = True
        else:
            print("Invalid input, Try again using '-'.")
    except ValueError:
        print("Invalid input, please enter a number.")


# Non-Current Liabilities
valid = False
while not valid:
    try:
        nonc_liabilities = float(
            input("Enter Total Non-Current Liabilities (Use -): ")
        )
        if nonc_liabilities <= 0:
            valid = True
        else:
            print("Invalid input, Try again using '-'.")
    except ValueError:
        print("Invalid input, please enter a number.")


# Share Capital
valid = False
while not valid:
    try:
        share_cap = float(input("Enter Share Capital or Initial Capital: "))
        if share_cap >= 0:
            valid = True
        else:
            print("Invalid input, Share Capital cannot be negative.")
    except ValueError:
        print("Invalid input, please enter a number.")


# Reserves
valid = False
while not valid:
    try:
        reserve = float(input("Enter Reserve: "))
        valid = True
    except ValueError:
        print("Invalid input, please enter a number.")


# Balance Sheet Calculations
tot_assets = curr_assets + nonc_assets
tot_liabilities = curr_liabilities + nonc_liabilities
a_l = tot_assets + tot_liabilities

equity = share_cap + reserve + final_profit_loss


# Balance Sheet Output
print("\n--- Balance Sheet ---")
print(f"Total Assets: €{tot_assets:.2f}")
print(f"Total Liabilities: €{abs(tot_liabilities):.2f}")
print(f"Equity: €{equity:.2f}")

if isclose(equity, a_l):
    print("The inserted data match (Assets - Liabilities = Equity).")
else:
    difference = abs(equity - a_l)
    print(
        f"The inserted data do not match. "
        f"Difference: €{difference:.2f}"
    )


# ==============================
# Financial Ratios
# ==============================
roce = None
roe = None
curr_ratio = None

print("\n--- Financial Ratios ---")


# ROCE
capital_employed = equity - nonc_liabilities

if capital_employed == 0:
    print("ROCE cannot be calculated: Capital Employed is zero.")
else:
    roce = operating_profit / capital_employed * 100
    print(f"ROCE: {roce:.2f}%")


# Generic Profit Margin Function
def calculate_margin(profit, turnover):
    if turnover == 0:
        return None
    return (profit / turnover) * 100


# Net Profit Margin
net_margin = calculate_margin(final_profit_loss, turnover)

if net_margin is None:
    print("Net Profit Margin cannot be calculated: Turnover is zero.")
else:
    print(f"Net Profit Margin: {net_margin:.2f}%")


# Operating Profit Margin
operating_margin = calculate_margin(operating_profit, turnover)

if operating_margin is None:
    print("Operating Profit Margin cannot be calculated: Turnover is zero.")
else:
    print(f"Operating Profit Margin: {operating_margin:.2f}%")


# Gross Profit Margin
gross_margin = calculate_margin(gross_profit, turnover)

if gross_margin is None:
    print("Gross Profit Margin cannot be calculated: Turnover is zero.")
else:
    print(f"Gross Profit Margin: {gross_margin:.2f}%")


# Current Ratio
if curr_liabilities == 0:
    print("Current Ratio cannot be calculated: Current Liabilities are zero.")
else:
    curr_ratio = curr_assets / -curr_liabilities
    print(f"Current Ratio: {curr_ratio:.2f}")

    if curr_ratio > 3:
        print(
            "Company may have excess current assets; "
            "further analysis is recommended."
        )
    elif 1 <= curr_ratio <= 2:
        print("Company is within the typical healthy range.")
    elif curr_ratio < 1:
        print("Company may be experiencing liquidity problems.")
    else:
        print("Company's liquidity position requires further analysis.")


# ROE
if equity == 0:
    print("ROE cannot be calculated: Equity is zero.")
else:
    roe = final_profit_loss / equity * 100
    print(f"Return on Equity (ROE): {roe:.2f}%")

#Data
financial_data = {
    "company_name": company_name,
    "fiscal_year": fiscal_year,
    "net_income": final_profit_loss,
    "equity": equity,
    "gross_profit": gross_profit,
    "operating_profit": operating_profit,
    "turnover": turnover,
    "total_assets": tot_assets,
    "total_liabilities": tot_liabilities,
    "current_assets": curr_assets,
    "current_liabilities": curr_liabilities,
    "non_current_assets": nonc_assets,
    "non_current_liabilities": nonc_liabilities,
    "roce": roce,
    "roe": roe,
    "net_margin": net_margin,
    "operating_margin": operating_margin,
    "gross_margin": gross_margin,
    "current_ratio": curr_ratio,
}