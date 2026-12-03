import re

# Read r.html
with open('/Users/abidkarim/Desktop/abid workspace/client2/giordana/r.html', 'r') as f:
    r_content = f.read()

# Read shop-all-products.html
with open('/Users/abidkarim/Desktop/abid workspace/client2/giordana/shop-all-products.html', 'r') as f:
    shop_content = f.read()

# Extract products array from r.html
# Find const products = [ ... ];
# Since the array might contain nested braces, we can use a simpler approach since it ends before "// DOM Elements"
start_marker = 'const products = ['
end_marker = '];\n\n  // DOM Elements'

start_idx = r_content.find(start_marker)
if start_idx == -1:
    print("Could not find start marker in r.html")
    exit(1)

end_idx = r_content.find(end_marker, start_idx)
if end_idx == -1:
    print("Could not find end marker in r.html")
    exit(1)

products_array = r_content[start_idx:end_idx + 2]

# Replace in shop-all-products.html
shop_start_idx = shop_content.find(start_marker)
shop_end_idx = shop_content.find(end_marker, shop_start_idx)

if shop_start_idx != -1 and shop_end_idx != -1:
    new_shop_content = shop_content[:shop_start_idx] + products_array + shop_content[shop_end_idx + 2:]
    with open('/Users/abidkarim/Desktop/abid workspace/client2/giordana/shop-all-products.html', 'w') as f:
        f.write(new_shop_content)
    print("Successfully replaced products array.")
else:
    print("Could not find products array in shop-all-products.html")
