import json
import random
from faker import Faker
import logging

# Import your custom logger setup and constants
from src.logging_function.logger import setup_logging  # Ensure this points to your logger setup
from src.config.file_paths import FEW_SHOT_EXAMPLES_PATH  # Path for saving JSON data
from src.config.constants import CARRIERS, PRODUCT_DESCRIPTIONS, DELIVERY_STATUSES, PAYMENT_STATUSES, SERVICE_STATUSES

# Set up logging
setup_logging()

class DataGenerator:
    def __init__(self):
        self.fake = Faker()

    def generate_sentence_and_entities(self, sentence_type, entities):
        """Generates a sentence and includes only the relevant entities based on the sentence type."""
        if sentence_type == "short":
            input_text = (
                f"Order ID {entities['order_id']} was shipped via {entities['carrier']} "
                f"from {entities['from_location']} to {entities['to_location']} "
                f"with {entities['quantity']} units of {entities['product_description']}."
            )
            relevant_entities = {
                "Order ID": entities["order_id"],
                "Carrier": entities["carrier"],
                "From Location": entities["from_location"],
                "To Location": entities["to_location"],
                "Quantity": entities["quantity"],
                "Product Description": entities["product_description"],
            }
        elif sentence_type == "intermediate":
            input_text = (
                f"Shipment ID {entities['shipment_id']}, containing {entities['quantity']} units of "
                f"{entities['product_description']} (SKU: {entities['sku']}), was dispatched on "
                f"{entities['shipment_date']} via {entities['carrier']} from {entities['from_location']} "
                f"to {entities['to_location']}. The estimated delivery date is "
                f"{entities['estimated_delivery_date']}."
            )
            relevant_entities = {
                "Shipment ID": entities["shipment_id"],
                "Quantity": entities["quantity"],
                "Product Description": entities["product_description"],
                "SKU": entities["sku"],
                "Shipment Date": entities["shipment_date"],
                "Carrier": entities["carrier"],
                "From Location": entities["from_location"],
                "To Location": entities["to_location"],
                "Estimated Delivery Date": entities["estimated_delivery_date"],
            }
        elif sentence_type == "long":
            input_text = (
                f"The order with ID {entities['order_id']} was shipped on "
                f"{entities['shipment_date']} from {entities['from_location']} to "
                f"{entities['to_location']} via {entities['carrier']}. The shipment contains "
                f"{entities['quantity']} units of {entities['product_description']} (SKU: {entities['sku']}), "
                f"with a shipping cost of {entities['shipping_cost']}. The current delivery status is "
                f"'{entities['delivery_status']}'."
            )
            relevant_entities = {
                "Order ID": entities["order_id"],
                "Shipment Date": entities["shipment_date"],
                "From Location": entities["from_location"],
                "To Location": entities["to_location"],
                "Carrier": entities["carrier"],
                "Quantity": entities["quantity"],
                "Product Description": entities["product_description"],
                "SKU": entities["sku"],
                "Shipping Cost": entities["shipping_cost"],
                "Delivery Status": entities["delivery_status"],
            }
        elif sentence_type == "very_long":
            input_text = (
                f"Customer {entities['customer_name']} can contact {entities['contact_information']} regarding "
                f"order ID {entities['order_id']}, shipped on {entities['shipment_date']} from "
                f"{entities['from_location']} to {entities['to_location']} via {entities['carrier']}. The shipment, "
                f"identified by ID {entities['shipment_id']}, contains {entities['quantity']} units of "
                f"{entities['product_description']} (SKU: {entities['sku']}). The estimated delivery date was "
                f"{entities['estimated_delivery_date']}, but the actual delivery occurred on "
                f"{entities['actual_delivery_date']}. The shipping cost was ${entities['shipping_cost']}, and "
                f"the payment status is '{entities['payment_status']}'."
            )
            relevant_entities = {
              "Customer Name": entities["customer_name"],
              "Contact Information": entities["contact_information"],
              "Order ID": entities["order_id"],
              "Shipment Date": entities["shipment_date"],
              "From Location": entities["from_location"],
              "To Location": entities["to_location"],
              "Carrier": entities["carrier"],
              "Shipment ID": entities["shipment_id"],
              "Quantity": entities["quantity"],
              "Product Description": entities["product_description"],
              "SKU": entities["sku"],
              "Estimated Delivery Date": entities["estimated_delivery_date"],
              "Actual Delivery Date": entities["actual_delivery_date"],
              "Shipping Cost": entities["shipping_cost"],
              "Payment Status": entities["payment_status"]
            }
        else:
            input_text = (
               f"Order ID {entities['order_id']} was shipped from {entities['from_location']} to "
               f"{entities['to_location']} on {entities['shipment_date']} via {entities['carrier']}. "
               f"The shipment ID is {entities['shipment_id']}, and the package contains "
               f"{entities['quantity']} units of {entities['product_description']} (SKU: {entities['sku']}). "
               f"The estimated delivery date was {entities['estimated_delivery_date']}, while the actual delivery date is "
               f"{entities['actual_delivery_date']}. The shipping cost was ${entities['shipping_cost']}, and "
               f"the payment status is '{entities['payment_status']}'. Customer "
               f"{entities['customer_name']} can reach out at {entities['contact_information']} for any inquiries regarding the service, currently marked as '{entities.get('service_status', 'N/A')}'."
            )
            relevant_entities = {
              key: value for key, value in entities.items() if key not in ["customer_name", "contact_information"]
            }  # Include all except these two for brevity

        return input_text, relevant_entities

    def generate_diverse_example(self, sentence_type):
        """Generates dynamic data and creates a diverse sentence with corresponding entity output."""
        # Create a dictionary of random data using Faker
        logging.info(f"Generating diverse example for sentence type: {sentence_type}")
        
        entities = {
            "shipment_id": self.fake.uuid4(),
            "order_id": self.fake.uuid4(),
            "carrier": random.choice(CARRIERS),
            "from_location": self.fake.city(),
            "to_location": self.fake.city(),
            "shipment_date": self.fake.date_this_year().isoformat(),
            "estimated_delivery_date": self.fake.date_this_year().isoformat(),
            "actual_delivery_date": self.fake.date_this_year().isoformat(),
            "sku": self.fake.bothify("SKU??????"),
            "product_description": random.choice(PRODUCT_DESCRIPTIONS),
            "quantity": random.randint(1, 50),
            "shipping_cost": round(random.uniform(10, 100), 2),
            "delivery_status": random.choice(DELIVERY_STATUSES),
            "payment_status": random.choice(PAYMENT_STATUSES),
            "customer_name": self.fake.name(),
            "contact_information": self.fake.phone_number(),
            "service_status": random.choice(SERVICE_STATUSES),
        }

        input_text, output_data = self.generate_sentence_and_entities(sentence_type, entities)
        
        return input_text, output_data

    def generate_examples(self):
        """Generates multiple examples and saves them to JSON."""
        examples = []

        # Fixed sentence types as per your original notebook
        sentence_types = ["short", "intermediate", "long", "very_long"]

        # Generate examples for each specified type
        for sentence_type in sentence_types:
            input_text, output_data = self.generate_diverse_example(sentence_type)
            examples.append({"input": input_text, "output": output_data})

        # Save to JSON using the path from file_paths.py
        with open(FEW_SHOT_EXAMPLES_PATH, 'w') as f:
            json.dump(examples, f, indent=4)

        logging.info(f"{len(examples)} NER examples generated and saved to '{FEW_SHOT_EXAMPLES_PATH}'.")

if __name__ == "__main__":
    generator = DataGenerator()
    generator.generate_examples()