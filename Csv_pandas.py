import pandas as pd

# Define the file path using a raw string
file_path = r"C:\Users\32472\Desktop\PYTHON PROJECT\hotel_booking_csv.csv"

# Read the CSV file into a DataFrame
df = pd.read_csv(file_path)

# Calculate the percentage of canceled bookings
percentage_canceled = (df['is_canceled'].sum() / len(df)) * 100

# Print the result
print(f"Percentage of canceled bookings: {percentage_canceled:.2f}%")

# Calculate the total number of overnight stays for each booking
df['total_stays'] = df['stays_in_weekend_nights'] + df['stays_in_week_nights']

# Calculate the average value of overnight stays
average_stays = df['total_stays'].mean()

#Calculate the average value of weekend overnight stays
weekend_average_stays = df['stays_in_weekend_nights'].mean()

#Calculate the average value of week overnight stays
week_average_stays = df['stays_in_week_nights'].mean()

# Print the result
print(f"Average number of overnight stays: {average_stays:.2f}")
print(f"Average number of weekend overnight stays: {weekend_average_stays:.2f}")
print(f"Average number of week overnight stays: {week_average_stays:.2f}")

# Convert the 'reservation_status_date' column to datetime format
df['reservation_status_date'] = pd.to_datetime(df['reservation_status_date'])

# Extract the month from the 'reservation_status_date' column
df['reservation_month'] = df['reservation_status_date'].dt.month

# Calculate the booking distribution per month
monthly_booking_distribution = df['reservation_month'].value_counts().sort_index()

# Print the booking distribution per month
print("Booking distribution per month:")
print(monthly_booking_distribution)

# Optional: If you want to display month names instead of numbers
monthly_booking_distribution.index = monthly_booking_distribution.index.map({1: 'January', 2: 'February', 3: 'March', 4: 'April',
                                                                             5: 'May', 6: 'June', 7: 'July', 8: 'August',
                                                                             9: 'September', 10: 'October', 11: 'November', 12: 'December'})
print("\nBooking distribution per month (with names):")
print(monthly_booking_distribution)

# Define the seasons based on months
def get_season(month):
    if month in [3, 4, 5]:
        return 'Spring'
    elif month in [6, 7, 8]:
        return 'Summer'
    elif month in [9, 10, 11]:
        return 'Autumn'
    else:
        return 'Winter'

# Extract the month from the 'reservation_status_date' column
df['reservation_month'] = df['reservation_status_date'].dt.month

# Map the month to the season
df['season'] = df['reservation_month'].apply(get_season)

# Calculate the booking distribution per season
season_booking_distribution = df['season'].value_counts()

# Print the booking distribution per season
print("Booking distribution per season:")
print(season_booking_distribution)

# Calculate the distribution per room type
room_type_distribution = df['reserved_room_type'].value_counts()

# Print the distribution per room type
print("Distribution per room type:")
print(room_type_distribution)
# Filter bookings made by families
families = df[(df['adults'] >= 1) & ((df['children'] >= 1) | (df['babies'] >= 1))]

# Filter bookings made by couples
couples = df[(df['adults'] == 2) & (df['children'] == 0) & (df['babies'] == 0)]

# Filter bookings made by single travelers
single_travelers = df[(df['adults'] == 1) & (df['children'] == 0) & (df['babies'] == 0)]

# Calculate the number of bookings for each category
num_families = len(families)
num_couples = len(couples)
num_single_travelers = len(single_travelers)

# Print the results
print("Number of bookings made by families:", num_families)
print("Number of bookings made by couples:", num_couples)
print("Number of bookings made by single travelers:", num_single_travelers)



