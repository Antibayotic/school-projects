import json

# Load grocery data from JSON file
def load_grocery_data(filename="grocery_data.json"):
    """
    Reads the grocery data JSON file and returns the list of products (inventory).
    This data will be analyzed to find the most purchased product.
    """
    with open(filename, "r") as file:
        data = json.load(file)
    return data["groceryStore"]["inventory"]

# Find the most purchased product by unitsSold
def find_most_purchased_product(products):
    """
    Finds the product with the highest unitsSold value using a linear search.
    - Starts by assuming the first product is the most purchased.
    - Iterates through all products, updating the max when a product with higher unitsSold is found.
    Time complexity: O(n) because it checks each product once.
    Space complexity: O(1) since only one product reference is stored.
    """
    if not products:
        return None  # Handle empty list edge case gracefully
    max_product = products[0]
    for product in products[1:]:
        if product['unitsSold'] > max_product['unitsSold']:
            max_product = product
    return max_product

# Display products in a formatted table
def display_products(products):
    """
    Prints the list of products in a table format showing:
    Rank, Product Name, Category, and Price.
    """
    print(f"{'Rank':<5} {'Product Name':<30} {'Category':<15} {'Price ($)':>10}")
    print("-" * 65)
    for i, product in enumerate(products, start=1):
        print(f"{i:<5} {product['productName']:<30} {product['category']:<15} {product['price']:>10.2f}")
    print()

# Display most purchased product details with total revenue calculation
def display_most_purchased(product):
    """
    Prints detailed information about the most purchased product:
    - Name, Category, Price, Units Sold, Stock, and Total Revenue.
    Total Revenue = price * unitsSold.
    """
    if product is None:
        print("No products available.")
        return
    total_revenue = product['price'] * product['unitsSold']
    print("Most Purchased Product Details:")
    print(f"Name: {product['productName']}")
    print(f"Category: {product['category']}")
    print(f"Price: ${product['price']:.2f}")
    print(f"Units Sold: {product['unitsSold']}")
    print(f"Stock: {product['stock']}")
    print(f"Total Revenue: ${total_revenue:.2f}")
    print()

# Main function to run the program
def main():
    # Load the product list from JSON file
    products = load_grocery_data()

    print("Original Product List:")
    display_products(products)  # Show all products unsorted

    # Find and display the most purchased product
    most_purchased = find_most_purchased_product(products)
    display_most_purchased(most_purchased)

if __name__ == "__main__":
    main()
