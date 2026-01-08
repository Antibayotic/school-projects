import json

# Load grocery data from JSON file
def load_grocery_data(filename="grocery_data.json"):
    """
    Reads the grocery data JSON file and returns the list of products (inventory).
    This is the initial data we will sort by price.
    """
    with open(filename, "r") as file:
        data = json.load(file)
    return data["groceryStore"]["inventory"]

# Bubble Sort: Sort products by price (ascending)
def bubble_sort(products):
    """
    Implements Bubble Sort algorithm to sort products by price in ascending order.
    - Compares adjacent products and swaps if out of order.
    - After each pass, the most expensive product bubbles to the right.
    - Stops early if no swaps occur in a pass (optimized).
    Time complexity: O(n^2) worst/average, O(n) best case (already sorted).
    Space complexity: O(1) (in-place sorting on a copy).
    """
    sorted_products = products.copy()  # Copy to preserve original list
    n = len(sorted_products)
    for i in range(n):
        swapped = False
        # Compare adjacent pairs up to the last unsorted element
        for j in range(0, n - i - 1):
            if sorted_products[j]['price'] > sorted_products[j + 1]['price']:
                # Swap if left product is more expensive than right
                sorted_products[j], sorted_products[j + 1] = sorted_products[j + 1], sorted_products[j]
                swapped = True
        if not swapped:
            # No swaps means list is sorted; stop early
            break
    return sorted_products

# Selection Sort: Sort products by price (ascending)
def selection_sort(products):
    """
    Implements Selection Sort algorithm to sort products by price in ascending order.
    - Divides list into sorted and unsorted sections.
    - Finds the cheapest product in unsorted section and swaps it to the front.
    - Performs exactly one swap per iteration.
    Time complexity: O(n^2) in all cases.
    Space complexity: O(1) (in-place sorting on a copy).
    """
    sorted_products = products.copy()  # Copy to preserve original list
    n = len(sorted_products)
    for i in range(n):
        min_index = i
        # Find index of minimum priced product in unsorted section
        for j in range(i + 1, n):
            if sorted_products[j]['price'] < sorted_products[min_index]['price']:
                min_index = j
        # Swap minimum product with first unsorted product if needed
        if min_index != i:
            sorted_products[i], sorted_products[min_index] = sorted_products[min_index], sorted_products[i]
    return sorted_products

# Insertion Sort: Sort products by price (ascending)
def insertion_sort(products):
    """
    Implements Insertion Sort algorithm to sort products by price in ascending order.
    - Builds sorted section from left to right.
    - Inserts each new product into its correct position by shifting larger products right.
    - Efficient for nearly sorted data.
    Time complexity: O(n^2) worst case, O(n) best case (already sorted).
    Space complexity: O(1) (in-place sorting on a copy).
    """
    sorted_products = products.copy()  # Copy to preserve original list
    n = len(sorted_products)
    for i in range(1, n):
        key_product = sorted_products[i]
        j = i - 1
        # Shift products larger than key_product to the right
        while j >= 0 and sorted_products[j]['price'] > key_product['price']:
            sorted_products[j + 1] = sorted_products[j]
            j -= 1
        # Insert key_product in its correct position
        sorted_products[j + 1] = key_product
    return sorted_products

# Display products in a formatted table
def display_products(products):
    """
    Prints the list of products in a neat table format showing:
    Rank, Product Name, Category, and Price.
    """
    print(f"{'Rank':<5} {'Product Name':<30} {'Category':<15} {'Price ($)':>10}")
    print("-" * 65)
    for i, product in enumerate(products, start=1):
        print(f"{i:<5} {product['productName']:<30} {product['category']:<15} {product['price']:>10.2f}")
    print()

def main():
    # Load the original unsorted product list from JSON
    products = load_grocery_data()

    print("Original Product List:")
    display_products(products)  # Show unsorted products

    # Sort using Bubble Sort and display results
    bubble_sorted = bubble_sort(products)
    print("Products Sorted by Price (Bubble Sort):")
    display_products(bubble_sorted)

    # Sort using Selection Sort and display results
    selection_sorted = selection_sort(products)
    print("Products Sorted by Price (Selection Sort):")
    display_products(selection_sorted)

    # Sort using Insertion Sort and display results
    insertion_sorted = insertion_sort(products)
    print("Products Sorted by Price (Insertion Sort):")
    display_products(insertion_sorted)

if __name__ == "__main__":
    main()
