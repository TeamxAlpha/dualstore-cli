from pymongo import MongoClient
from datetime import timezone, datetime
from bson import ObjectId

class MongoDBClient:
    def __init__(self):
        self.client = MongoClient("mongodb://localhost:27017/")
        self.db = self.client["dualstore"]

    def insert_product(self, product):
        return self.db.products.insert_one(product)

    def list_products(self):
        return list(self.db.products.find())

    def insert_log(self, msg):
        return self.db.logs.insert_one(
            {"message": msg, "timestamp": datetime.now(timezone.utc)}
        )

    def update_product_name(self, product_id, new_name):
        try:
            oid = ObjectId(product_id)
        except Exception:
            print("Invalid Product ID format. Must be a valid ObjectId.")
            return
        
        results = self.db.products.update_one(
            {"_id": oid},
            {"$set": {"name": new_name}}
        )
        if results.matched_count == 0:
            print(f"No product found with id {product_id}")
        else:
            print(f"Product {product_id} updated successfully")

    def delete_product(self, product_id):
        self.db.products.delete_one({"_id": product_id})
