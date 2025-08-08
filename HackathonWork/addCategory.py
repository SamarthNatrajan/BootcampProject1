import oracledb
from datetime import datetime
from db_config import get_connection

# -------------------------
# Database Connection
# -------------------------
connection = get_connection()
cursor = connection.cursor()

# -------------------------
# Step 1: Drop & Create Category Table
# -------------------------
cursor.execute("""
BEGIN
   EXECUTE IMMEDIATE 'DROP TABLE category';
EXCEPTION
   WHEN OTHERS THEN
      IF SQLCODE != -942 THEN
         RAISE;
      END IF;
END;
""")

cursor.execute("""
CREATE TABLE category (
    category_id       NUMBER PRIMARY KEY,
    category_name     VARCHAR2(255) NOT NULL,
    description       VARCHAR2(500),
    keywords          CLOB,
    created_by_userid VARCHAR2(36),
    created_at        TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at        TIMESTAMP DEFAULT CURRENT_TIMESTAMP
)
""")

print("✅ Table 'category' created successfully!")

# -------------------------
# Step 2: Define Categories with Keywords
# -------------------------
categories = [
    ("Groceries", "Purchases from supermarkets, grocery stores, and food marts",
        ["grocery", "supermarket", "big bazaar", "foodmart", "d-mart", "aldi", "walmart", "kroger"]),
    ("Dining & Restaurants", "Meals, cafes, fast food, and restaurants",
        ["restaurant", "cafe", "pizza", "burger", "mcdonald", "dominos", "kfc", "starbucks"]),
    ("Transportation", "Fuel, public transport, taxi, ride-hailing",
        ["fuel", "petrol", "diesel", "uber", "ola", "taxi", "metro", "bus ticket"]),
    ("Utilities", "Electricity, water, gas, phone, internet",
        ["electric", "power", "water bill", "gas bill", "internet", "broadband", "recharge", "airtel"]),
    ("Rent & Mortgage", "Monthly rent, mortgage payments",
        ["rent", "landlord", "lease", "mortgage", "emi home loan"]),
    ("Entertainment", "Movies, concerts, subscriptions, streaming",
        ["movie", "cinema", "spotify", "netflix", "concert", "theatre", "disney"]),
    ("Healthcare", "Medical bills, pharmacy, insurance premiums",
        ["hospital", "clinic", "pharmacy", "medicine", "apollo", "insurance", "medicare"]),
    ("Shopping", "Clothing, electronics, home goods",
        ["shopping", "amazon", "flipkart", "myntra", "bestbuy", "electronics", "zara", "ikea"]),
    ("Travel", "Flights, hotels, vacations",
        ["flight", "airlines", "hotel", "airbnb", "tour", "vacation", "trip"]),
    ("Education", "School fees, books, courses",
        ["school", "college", "university", "tuition", "course", "exam fee", "bookstore"]),
    ("Insurance", "Health, auto, home insurance payments",
        ["insurance", "policy premium", "life cover", "motor insurance"]),
    ("Savings & Investments", "Deposits, stock purchases, retirement contributions",
        ["deposit", "mutual fund", "stock", "sip", "nps", "retirement"]),
    ("Debt Payments", "Credit card bills, loan repayments",
        ["loan repayment", "credit card payment", "emi"]),
    ("Personal Care", "Salon, spa, beauty products",
        ["salon", "spa", "haircut", "beauty", "makeup"]),
    ("Gifts & Donations", "Charity contributions, gifts",
        ["donation", "charity", "gift"]),
    ("Miscellaneous", "Uncategorized or rare expenses",
        ["misc", "other", "uncategorized"]),
    ("Income", "Salary, business income, investment returns",
        ["salary", "payroll", "income", "dividend", "bonus", "pension", "refund"])
]

# -------------------------
# Step 3: Insert Categories
# -------------------------
for idx, (name, desc, keywords) in enumerate(categories, start=1):
    created_at = datetime.now()
    updated_at = datetime.now()
    keywords_str = ",".join(keywords)  # Store as comma-separated in CLOB

    cursor.execute("""
        INSERT INTO category (
            category_id, category_name, description, keywords,
            created_by_userid, created_at, updated_at
        ) VALUES (:1, :2, :3, :4, :5, :6, :7)
    """, (idx, name, desc, keywords_str,
          None, created_at, updated_at))  # created_by_userid = NULL

connection.commit()
print("✅ Categories inserted successfully!")

# -------------------------
# Close Connection
# -------------------------
cursor.close()
connection.close()
