
# Mobile Data Pack Checker

name = input("Enter your name: ")
limit_gb = float(input("Enter your daily data pack limit (in GB): "))
used_mb = float(input("Enter data used today (in MB): "))

# Convert MB to GB (1 GB = 1024 MB)
used_gb = round(used_mb / 1024, 2)

# Calculate the percentage of data used
percentage_used = round(used_gb / limit_gb * 100, 2)

# Calculate the data remaining (never less than 0)
if used_gb >= limit_gb:
    remaining_gb = 0

else:
    remaining_gb = round(limit_gb - used_gb, 2)

# Decide the data status
if percentage_used >= 100:
    status = "Data Exhausted! Speed reduced."

elif percentage_used >= 80:
    status = "Running Low! Switch to Wi-Fi."

elif percentage_used >= 50:
    status = "Half Used. Use Carefully."

else:
    status = "Safe. Enjoy!"

print("\n----- DATA USAGE REPORT -----")
print("User:", name)
print("Daily Pack Limit:", limit_gb, "GB")
print("Data Used:", used_mb, "MB =", used_gb, "GB")
print("Percentage Used:", percentage_used, "%")
print("Data Remaining:", remaining_gb, "GB")
print("Status:", status)
