# constants.py

import random

# List of carriers
CARRIERS = [
    "DHL", "FedEx", "UPS", "USPS", "Aramex", "SF Express"
]

# List of product descriptions
PRODUCT_DESCRIPTIONS = [
    "Smartphones", "Laptops", "Coffee Machines", "Office Chairs",
    "Gaming Consoles", "Smart Watches"
]

# Delivery and payment statuses
DELIVERY_STATUSES = ["In Transit", "Delivered", "Delayed", "Cancelled", "Out for Delivery"]
PAYMENT_STATUSES = ["Paid", "Unpaid", "Refunded", "Pending"]
SERVICE_STATUSES = ["Active", "Inactive", "Under Review", "Suspended"]

# Sentence templates
SENTENCE_TEMPLATES = {
    "short": "Order ID {order_id} was shipped via {carrier} from {from_location} to {to_location} with {quantity} units of {product_description}.",
    "intermediate": ("Shipment ID {shipment_id}, containing {quantity} units of {product_description} (SKU: {sku}), "
                     "was dispatched on {shipment_date} via {carrier} from {from_location} to {to_location}. "
                     "The estimated delivery date is {estimated_delivery_date}."),
    "long": ("The order with ID {order_id} was shipped on {shipment_date} from {from_location} to {to_location} "
             "via {carrier}. The shipment contains {quantity} units of {product_description} (SKU: {sku})."),
    "very_long": ("Customer {customer_name} can contact {contact_information} regarding order ID {order_id}, "
                  "shipped on {shipment_date} from {from_location} to {to_location} via {carrier}. "
                  "The shipment contains {quantity} units of {product_description} (SKU: {sku}). "
                  "The shipping cost was ${shipping_cost}, and the payment status is '{payment_status}'.")
}