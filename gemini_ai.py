import google.generativeai as genai

from config import GEMINI_API_KEY
from tools import (
    order_lookup_tool,
    product_lookup_tool,
    faq_lookup_tool,
    refund_lookup_tool
)

genai.configure(api_key=GEMINI_API_KEY)

model = genai.GenerativeModel("gemini-2.5-flash")


def ask_gemini(message):

    msg = message.lower()

    # ==========================
    # ORDER TRACKING
    # ==========================

    words = message.split()

    for word in words:

        word = word.upper().strip(",.!?")

        if word.startswith("ORD") and len(word) > 3 and word[3:].isdigit():

            if "refund" in msg:

                refund = refund_lookup_tool(word)

                if isinstance(refund, dict):

                    return f"""
💰 Refund Details

🆔 Refund ID : {refund['Refund ID']}
📦 Order ID : {refund['Order ID']}
📋 Status : {refund['Status']}
💵 Amount : {refund['Amount']}
"""

                return refund

            order = order_lookup_tool(word)

            if isinstance(order, dict):

                return f"""
📦 Order Details

🆔 Order ID : {order['Order ID']}
👤 Customer ID : {order['Customer ID']}
📦 Product : {order['Product']}
🚚 Status : {order['Status']}
💰 Price : {order['Price']}
"""

            return order

    # ==========================
    # PRODUCT SEARCH
    # ==========================

    product_names = [
        "wireless mouse",
        "gaming keyboard",
        "bluetooth speaker",
        "smart watch",
        "laptop stand"
    ]

    for product in product_names:

        if product in msg:

            data = product_lookup_tool(product)

            if isinstance(data, dict):

                return f"""
🛒 Product Details

📦 Product : {data['Product']}
🏷 Category : {data['Category']}
💰 Price : {data['Price']}
📦 Stock : {data['Stock']}
"""

            return data

    # ==========================
    # FAQ
    # ==========================

    faq_keywords = [
        "delivery",
        "cancel",
        "refund",
        "support",
        "cod"
    ]

    for keyword in faq_keywords:

        if keyword in msg:

            answer = faq_lookup_tool(keyword)

            if answer != "❌ FAQ not found.":

                return f"""
❓ FAQ

{answer}
"""

    # ==========================
    # GEMINI
    # ==========================

    prompt = f"""
You are LynxCart AI Customer Support.

Answer politely and briefly.

Customer message:
{message}
"""

    response = model.generate_content(prompt)

    return response.text