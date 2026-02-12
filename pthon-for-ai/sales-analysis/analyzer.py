import os 

#check kr rhe ki if we re in the right directory

print("Current Directory:", os.getcwd)

#check if our data files exist
data_path = "data/sales.csv"
if os.path.exists(data_path):
    print(f"✅ Found {data_path}")
else:
    print(f"❌ Cannot find {data_path}")
    print("Make sure you're running from the sales-analysis folder!")

