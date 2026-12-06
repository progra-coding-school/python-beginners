
# Mobile Data Pack Checker Using Functions

def get_data_details():
    name = input("Enter your name: ")
    limit_gb = float(input("Enter your daily data pack limit (in GB): "))
    used_mb = float(input("Enter data used today (in MB): "))
    return name, limit_gb, used_mb


def convert_mb_to_gb(data_mb):
    data_gb = round(data_mb / 1024, 2)
    return data_gb


def calculate_percentage_used(used_gb, limit_gb):
    percentage_used = round(used_gb / limit_gb * 100, 2)
    return percentage_used


def calculate_data_remaining(used_gb, limit_gb):

    if used_gb >= limit_gb:
        remaining_gb = 0

    else:
        remaining_gb = round(limit_gb - used_gb, 2)

    return remaining_gb


def get_data_status(percentage_used):

    if percentage_used >= 100:
        status = "Data Exhausted! Speed reduced."

    elif percentage_used >= 80:
        status = "Running Low! Switch to Wi-Fi."

    elif percentage_used >= 50:
        status = "Half Used. Use Carefully."

    else:
        status = "Safe. Enjoy!"

    return status


def display_report(name, limit_gb, used_mb, used_gb,
                   percentage_used, remaining_gb, status):
    print("\n----- DATA USAGE REPORT -----")
    print("User:", name)
    print("Daily Pack Limit:", limit_gb, "GB")
    print("Data Used:", used_mb, "MB =", used_gb, "GB")
    print("Percentage Used:", percentage_used, "%")
    print("Data Remaining:", remaining_gb, "GB")
    print("Status:", status)


# Main Program

name, limit_gb, used_mb = get_data_details()

used_gb = convert_mb_to_gb(used_mb)

percentage_used = calculate_percentage_used(used_gb, limit_gb)

remaining_gb = calculate_data_remaining(used_gb, limit_gb)

status = get_data_status(percentage_used)

display_report(name, limit_gb, used_mb, used_gb,
               percentage_used, remaining_gb, status)
