
import csv
import random
from pathlib import Path
from datetime import datetime, timedelta
from faker import Faker

fake = Faker("fr_FR")
random.seed(42)
Faker.seed(42)

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data"
DATA_DIR.mkdir(exist_ok=True)

NB_BRANCHES = 30
NB_CUSTOMERS = 1000
NB_ACCOUNTS = 3000
NB_TRANSACTIONS = 100_000

START_DATE = datetime(2024, 1, 1)
END_DATE = datetime(2025, 12, 31)

CITIES = [
    "Rabat", "Casablanca", "Marrakech",
    "Tanger", "Fes", "Agadir",
    "Meknes", "Oujda", "Kenitra",
    "Tetouan"
]

def random_date(start, end):
    delta = end - start
    seconds = random.randint(0, int(delta.total_seconds()))
    return start + timedelta(seconds=seconds)

def save_csv(filename, headers, rows):
    path = DATA_DIR / filename

    with open(path, "w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow(headers)
        writer.writerows(rows)

    print(f"{filename}: {len(rows)} rows generated")


# =========================================
# 1. GENERATE BRANCHES
# =========================================

branches = []

for i in range(1, NB_BRANCHES + 1):
    city = random.choice(CITIES)

    branches.append([
        i,
        f"Branch_{city}_{i}",
        city
    ])

save_csv(
    "branches.csv",
    ["branch_id", "branch_name", "city"],
    branches
)


# =========================================
# 2. GENERATE CUSTOMERS
# =========================================

customers = []

for i in range(1, NB_CUSTOMERS + 1):
    customers.append([
        i,
        fake.name(),
        random.choice(CITIES),
        random_date(
            datetime(2020, 1, 1),
            datetime(2025, 12, 31)
        ).date()
    ])

save_csv(
    "customers.csv",
    ["customer_id", "name", "city", "registration_date"],
    customers
)


# =========================================
# 3. GENERATE ACCOUNTS
# =========================================

accounts = []

for i in range(1, NB_ACCOUNTS + 1):
    customer_id = random.randint(1, NB_CUSTOMERS)
    branch_id = random.randint(1, NB_BRANCHES)

    account_type = random.choice([
        "SAVINGS",
        "CURRENT",
        "BUSINESS"
    ])

    balance = round(random.uniform(100, 100000), 2)

    accounts.append([
        i,
        customer_id,
        branch_id,
        account_type,
        balance,
        random_date(
            datetime(2020, 1, 1),
            END_DATE
        ).date()
    ])

save_csv(
    "accounts.csv",
    [
        "account_id", "customer_id", "branch_id",
        "account_type", "balance", "created_at"
    ],
    accounts
)


# =========================================
# 4. GENERATE TRANSACTIONS
# =========================================

transactions = []

for i in range(1, NB_TRANSACTIONS + 1):
    account_id = random.randint(1, NB_ACCOUNTS)

    amount = round(random.uniform(10, 10000), 2)
    fee = round(amount * random.uniform(0.001, 0.01), 2)

    transaction_date = random_date(
        START_DATE,
        END_DATE
    )

    status = random.choices(
        ["SUCCESS", "FAILED", "PENDING"],
        weights=[90, 7, 3]
    )[0]

    transaction_type = random.choice([
        "DEBIT",
        "CREDIT"
    ])

    transactions.append([
        i,
        account_id,
        amount,
        fee,
        transaction_date,
        status,
        transaction_type
    ])

    if i % 10000 == 0:
        print(f"{i} transactions generated")

save_csv(
    "generated_transactions.csv",
    [
        "transaction_id",
        "account_id",
        "amount",
        "fee_amount",
        "transaction_date",
        "status",
        "transaction_type"
    ],
    transactions
)

print("DATA GENERATION COMPLETED!")
