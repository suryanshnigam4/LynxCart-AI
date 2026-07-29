from database import (
    lookup_order,
    lookup_customer,
    lookup_product,
    search_faq,
    lookup_refund
)


def order_lookup_tool(order_id):
    return lookup_order(order_id)


def customer_lookup_tool(customer_id):
    return lookup_customer(customer_id)


def product_lookup_tool(product_name):
    return lookup_product(product_name)


def faq_lookup_tool(question):
    return search_faq(question)


def refund_lookup_tool(order_id):
    return lookup_refund(order_id)