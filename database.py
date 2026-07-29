import pandas as pd

# -------------------------------
# Load CSV Files
# -------------------------------

customers = pd.read_csv("data/customers.csv")
orders = pd.read_csv("data/orders.csv")
products = pd.read_csv("data/products.csv")
refunds = pd.read_csv("data/refunds.csv")
faq = pd.read_csv("data/faq.csv")

# Remove any hidden spaces/newlines
orders["order_id"] = orders["order_id"].astype(str).str.strip()
customers["customer_id"] = customers["customer_id"].astype(str).str.strip()

# -------------------------------
# Lookup Order
# -------------------------------

def lookup_order(order_id):

    order_id = str(order_id).strip().upper()

    print("\n======================")
    print("Searching for:", repr(order_id))
    print("CSV values:")
    print(orders["order_id"].tolist())
    print("======================\n")

    result = orders.loc[
        orders["order_id"] == order_id
    ]

    if result.empty:
        return "❌ Order not found."

    order = result.iloc[0]

    return {
        "Order ID": order["order_id"],
        "Customer ID": order["customer_id"],
        "Product": order["product"],
        "Status": order["status"],
        "Price": f"₹{order['price']}"
    }

# -------------------------------
# Lookup Customer
# -------------------------------

def lookup_customer(customer_id):

    customer_id = str(customer_id).strip().upper()

    result = customers.loc[
        customers["customer_id"] == customer_id
    ]

    if result.empty:
        return "❌ Customer not found."

    customer = result.iloc[0]

    return {
        "Customer ID": customer["customer_id"],
        "Name": customer["name"],
        "Email": customer["email"],
        "Phone": customer["phone"],
        "City": customer["city"]
    }

# -------------------------------
# Lookup Product
# -------------------------------

def lookup_product(product_name):

    result = products.loc[
        products["name"].str.lower().str.strip()
        == product_name.lower().strip()
    ]

    if result.empty:
        return "❌ Product not found."

    product = result.iloc[0]

    return {
        "Product": product["name"],
        "Category": product["category"],
        "Price": f"₹{product['price']}",
        "Stock": int(product["stock"])
    }

# -------------------------------
# Search FAQ
# -------------------------------

def search_faq(question):

    question = question.lower()

    for _, row in faq.iterrows():

        if question in row["question"].lower():

            return row["answer"]

    return "❌ FAQ not found."

# -------------------------------
# Lookup Refund
# -------------------------------

def lookup_refund(order_id):

    order_id = str(order_id).strip().upper()

    refunds["order_id"] = refunds["order_id"].astype(str).str.strip().str.upper()

    result = refunds[
        refunds["order_id"] == order_id
    ]

    if result.empty:
        return "❌ Refund not found."

    refund = result.iloc[0]

    return {
        "Refund ID": refund["refund_id"],
        "Order ID": refund["order_id"],
        "Status": refund["status"],
        "Amount": f"₹{refund['amount']}"
    }