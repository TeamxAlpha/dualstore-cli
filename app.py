from client.postgres_client import PostgresClient
from client.mongo_client import MongoDBClient
import json
from benchmarks.benchmarks import benchmark_write

pg = PostgresClient()
mongo = MongoDBClient()


def menu():
    print("\nDualStore CLI")
    print("\t=======(POSTGRES)=======")
    print("1. Add Customer")
    print("2. List Customers")
    print("3. Update Customer Email")
    print("4. Delete Customer")
    print("\t=======(MONGODB)=======")
    print("5. Add Product")
    print("6. List Products")
    print("7. Update Product Name")
    print("8. Delete Product")
    print("\n9. Benchmark: Insert 1000 logs (MongoDB vs Postgres)")
    print("10. Exit")


def run():
    while True:
        menu()
        option = input("Choose: ")

        if option == "1":
            name = input("Name: ")
            email = input("Email: ")
            print(pg.create_customer(name, email))

        elif option == "2":
            print(pg.list_customers())

        elif option == "3":
            customer_id = int(input("Customer ID to update: "))
            new_email = input("New Email: ")
            pg.update_customer_email(customer_id, new_email)
            print(f"Customer {customer_id} email updated.")

        elif option == "4":
            customer_id = int(input("Customer ID to delete: "))
            pg.delete_customer(customer_id)
            print(f"Customer {customer_id} deleted.")

        elif option == "5":
            name = input("Product name: ")
            specs_input = input("Enter product specs as JSON (e.g., {\"dpi\":16000,\"buttons\":8}): ")
            try:
                specs = json.loads(specs_input)
            except json.JSONDecodeError:
                print("Invalid JSON format. Using empty specs {}")
                specs = {}
            print(mongo.insert_product({"name": name, "specs": specs}))

        elif option == "6":
            print(mongo.list_products())

        elif option == "7":
            product_id = input("Product ID to update: ")
            new_name = input("New Product Name: ")
            mongo.update_product_name(product_id, new_name)
            print(f"Product {product_id} updated.")

        elif option == "8":
            product_id = input("Product ID to delete: ")
            mongo.delete_product(product_id)
            print(f"Product {product_id} deleted.")

        elif option == "9":
            print("Running benchmark...")

            postgres_time = benchmark_write(
                lambda: pg.create_customer("temp", "temp@mail.com")
            )
            mongo_time = benchmark_write(lambda: mongo.insert_log("benchmark log"))

            print(f"PostgreSQL time: {postgres_time:.3f}s")
            print(f"MongoDB time: {mongo_time:.3f}s")

            if postgres_time > mongo_time:
                print("MongoDB was faster for high-volume inserts")
            else:
                print("PostgreSQL was faster (rare case)")

        elif option == "10":
            break


if __name__ == "__main__":
    run()
