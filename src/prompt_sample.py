import json

def format_few_shot_prompt(examples):
    """Formats the few-shot prompt using the provided examples."""
    prompt = """
        ### Task:
        You are an AI model trained to extract specific entities from shipment-related text. Your task is to analyze the provided sentence and identify various key entities related to the shipment. These entities can include:

        - Shipment ID: A unique identifier for the shipment.
        - Order ID: A unique identifier for the order.
        - Carrier: The company responsible for shipping the order (e.g., FedEx, UPS).
        = From Location: The location from which the shipment is being sent.
        - To Location: The destination location where the shipment is headed.
        - Shipment Date: The date the shipment was sent.
        - Estimated Delivery Date: The expected date of delivery.
        - Actual Delivery Date: The actual date the shipment was delivered.
        - Product Description: A description of the product being shipped.
        - Product ID/SKU: A unique identifier for the product.
        - Quantity: The number of units of the product in the shipment.
        - Shipping Cost: The total cost of shipping the order.
        - Delivery Status: The current status of the delivery (e.g., "In Transit", "Delivered").
        - Payment Status: The status of the payment (e.g., "Paid", "Pending").
        - Customer Name: The name of the customer receiving the shipment.
        - Contact Information: The contact details of the customer.
        - Service Status: The status of the service being provided (e.g., "Completed", "Pending").

        Below, I will provide you with example sentences that contain various shipment-related details. Your task is to extract and list the entities mentioned above in JSON format (key-value pairs only). Ensure the output includes only the JSON response. Do not print additional text or confirmations.

        ### Example:
        Sentence: "Order ID 12345 was shipped via FedEx from New York to Chicago on 2024-11-25. It contains 10 units of iPhone 12."
        Entities:
        {
        "Order ID": "12345",
        "Carrier": "FedEx",
        "From Location": "New York",
        "To Location": "Chicago",
        "Shipment Date": "2024-11-25",
        "Product Description": "iPhone 12",
        "Quantity": "10"
        }

        ### Additional Few-Shot Examples:
        """

    # Format each example into the prompt
    for example in examples:
        sentence = example['input']
        entities = example['output']
        formatted_example = f"Sentence: \"{sentence}\"\nEntities: {json.dumps(entities, indent=4)}\n"
        prompt += formatted_example

    return prompt