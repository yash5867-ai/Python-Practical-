
import csv
import statistics
from collections import defaultdict

data = [
[1,"2026-12-01","North","Electronics","Laptop",2,50000],
[2,"2026-12-02","South","Clothing","Shirt",5,1000],
[3,"2026-12-03","East","Food","Rice",10,50],
[4,"2026-12-04","West","Electronics","Mouse",None,500],
[5,"2026-12-05","North","Food","Milk",8,60],
[6,"2026-12-06","South","Clothing","Jeans",4,None],
[7,"2026-12-07","East","Electronics","Phone",3,20000],
[8,"2026-12-08","West","Food","Wheat",6,40],
[9,"2026-12-09","North","Clothing","Shoes",5,1500],
[10,"2026-12-10","South","Electronics","Tablet",2,15000],
[11,"2026-12-11","East","Food","Oil",7,120],
[12,"2026-12-12","West","Clothing","Tshirt",4,800],
[13,"2026-12-13","North","Electronics","Camera",3,25000],
[14,"2026-12-14","South","Food","Sugar",8,45],
[15,"2026-12-15","East","Clothing","Jacket",5,2000],
[1,"2026-12-01","North","Electronics","Laptop",2,50000],
[2,"2026-12-02","South","Clothing","Shirt",5,1000]
]

header = ["Order_ID","Date","Region","Category","Product","Units_Sold","Unit_Price"]

# Remove duplicates
unique = []
for row in data:
    if row not in unique:
        unique.append(row)

# Fill missing values using median
for col in [5, 6]:
    values = [r[col] for r in unique if r[col] is not None]
    med = statistics.median(values)
    for r in unique:
        if r[col] is None:
            r[col] = med

# Calculate sales
sales = {}
for r in unique:
    sales[r[0]] = r[5] * r[6]

# Save cleaned CSV
with open("sales_cleaned.csv", "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(header + ["Total_Sales"])
    for r in unique:
        w.writerow(r + [r[5] * r[6]])

print("CLEANED SALES DATA")
print(header + ["Total_Sales"])
for r in unique:
    print(r + [r[5] * r[6]])

# Group by region and category
for col, name in [(2, "REGION"), (3, "CATEGORY")]:
    groups = defaultdict(list)
    for r in unique:
        groups[r[col]].append(r[5] * r[6])

    print("\n", name, "SUMMARY")
    for k, v in groups.items():
        print(k, "Sum:", sum(v), "Mean:", round(statistics.mean(v), 2), "Count:", len(v))

# LOC and ILOC alternatives
print("\nLOC: Sales above 5000")
for r in unique:
    if r[5] * r[6] > 5000:
        print(r[0], r[4])

print("\nILOC: First 5 records")
for r in unique[:5]:
    print(r)

print("\nDESCRIPTIVE STATISTICS")
values = [r[5] * r[6] for r in unique]
print("Count:", len(values))
print("Mean:", statistics.mean(values))
print("Min:", min(values))
print("Max:", max(values))
print("Total:", sum(values))

print("\nReport saved as sales_cleaned.csv")
