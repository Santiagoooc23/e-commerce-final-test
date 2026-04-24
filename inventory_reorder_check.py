import csv
from io import StringIO

def check_reorder_items(csv_data):
    """
    Identifies all items where stock_level is below reorder_threshold
    and prints Product ID and Category of items needing reordering.
    """
    reorder_items = []
    
    # Parse CSV data
    reader = csv.DictReader(StringIO(csv_data))
    
    for row in reader:
        try:
            product_id = row['product_id'].strip()
            category = row['category'].strip()
            stock_level_str = row['stock_level'].strip()
            reorder_threshold_str = row['reorder_threshold'].strip()
            
            # Skip rows with missing or invalid stock level data
            if not stock_level_str or stock_level_str.lower() == "out of stock":
                if stock_level_str.lower() == "out of stock":
                    # Out of stock is below any threshold
                    reorder_items.append({
                        'product_id': product_id,
                        'category': category,
                        'stock_level': 'Out of Stock',
                        'reorder_threshold': reorder_threshold_str
                    })
                continue
            
            # Convert to integers for comparison
            stock_level = int(stock_level_str)
            reorder_threshold = int(reorder_threshold_str)
            
            # Check if stock is below reorder threshold
            if stock_level < reorder_threshold:
                reorder_items.append({
                    'product_id': product_id,
                    'category': category,
                    'stock_level': stock_level,
                    'reorder_threshold': reorder_threshold
                })
        
        except (ValueError, KeyError) as e:
            # Skip rows with invalid data
            continue
    
    return reorder_items


def print_reorder_report(reorder_items):
    """
    Prints a formatted report of items needing reordering.
    """
    if not reorder_items:
        print("No items need reordering at this time.")
        return
    
    print("=" * 70)
    print("INVENTORY REORDER REPORT")
    print("=" * 70)
    print(f"{'Product ID':<15} {'Category':<20} {'Stock Level':<15} {'Reorder Threshold':<15}")
    print("-" * 70)
    
    for item in reorder_items:
        print(f"{item['product_id']:<15} {item['category']:<20} {str(item['stock_level']):<15} {item['reorder_threshold']:<15}")
    
    print("-" * 70)
    print(f"Total items needing reorder: {len(reorder_items)}")
    print("=" * 70)


if __name__ == "__main__":
    # CSV data from the repository
    csv_data = """product_id,category,stock_level,reorder_threshold,unit_price
P1001,Electronics,45,50,299.99
P1002,Electronics,12,15,89.50
P1003,Home,8,10,45.00
P1004,Apparel,120,50,19.99
P1005,Electronics,5,20,550.00
P1006,Home,0,5,12.75
P1007,Apparel,Out of Stock,10,25.00
P1008,Electronics,60,40,120.00
P1009,Home,,15,35.50
P1010,Apparel,2,5,9.99"""
    
    # Check for items needing reorder
    reorder_items = check_reorder_items(csv_data)
    
    # Print the report
    print_reorder_report(reorder_items)\n