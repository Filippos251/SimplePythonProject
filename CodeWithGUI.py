import tkinter as tk
from tkinter import scrolledtext
import pandas as pd

# Define the file path
file_path = r"C:\Users\32472\Desktop\hotel_booking_csv.csv"

# Read the CSV file into a DataFrame
df = pd.read_csv(file_path)

# Calculate the percentage of canceled bookings
def calculate_percentage_canceled():
    percentage_canceled = (df['is_canceled'].sum() / len(df)) * 100
    return f"Percentage of canceled bookings: {percentage_canceled:.2f}%"

# Calculate the average number of overnight stays
def calculate_average_stays():
    df['total_stays'] = df['stays_in_weekend_nights'] + df['stays_in_week_nights']
    average_stays = df['total_stays'].mean()
    return f"Average number of overnight stays: {average_stays:.2f}"

# Get the booking distribution per month
def get_monthly_booking_distribution():
    df['reservation_status_date'] = pd.to_datetime(df['reservation_status_date'])
    df['reservation_month'] = df['reservation_status_date'].dt.month
    monthly_distribution = df['reservation_month'].value_counts().sort_index()
    monthly_distribution.index = monthly_distribution.index.map({
        1: 'January', 2: 'February', 3: 'March', 4: 'April', 5: 'May', 6: 'June',
        7: 'July', 8: 'August', 9: 'September', 10: 'October', 11: 'November', 12: 'December'
    })
    return "Booking distribution per month:\n" + monthly_distribution.to_string()

# Get the booking distribution per season
def get_season_booking_distribution():
    def get_season(month):
        if month in [3, 4, 5]:
            return 'Spring'
        elif month in [6, 7, 8]:
            return 'Summer'
        elif month in [9, 10, 11]:
            return 'Autumn'
        else:
            return 'Winter'

    df['reservation_month'] = df['reservation_status_date'].dt.month
    df['season'] = df['reservation_month'].apply(get_season)
    season_distribution = df['season'].value_counts()
    return "Booking distribution per season:\n" + season_distribution.to_string()

# Get the distribution per room type
def get_room_type_distribution():
    room_type_distribution = df['reserved_room_type'].value_counts()
    return "Distribution per room type:\n" + room_type_distribution.to_string()

# Get the number of family, couple, and single traveler bookings
def get_booking_categories():
    families = df[(df['adults'] >= 1) & ((df['children'] >= 1) | (df['babies'] >= 1))]
    couples = df[(df['adults'] == 2) & (df['children'] == 0) & (df['babies'] == 0)]
    single_travelers = df[(df['adults'] == 1) & (df['children'] == 0) & (df['babies'] == 0)]
    
    num_families = len(families)
    num_couples = len(couples)
    num_single_travelers = len(single_travelers)
    
    return (f"Number of bookings made by families: {num_families}\n"
            f"Number of bookings made by couples: {num_couples}\n"
            f"Number of bookings made by single travelers: {num_single_travelers}")

# Create the main window
root = tk.Tk()
root.title("Hotel Booking Analysis")

# Create a scrolled text area
text_area = scrolledtext.ScrolledText(root, wrap=tk.WORD, width=80, height=20)
text_area.grid(row=0, column=0, padx=10, pady=10, columnspan=2)

# Function to display result based on button click
def display_result(func):
    text_area.delete(1.0, tk.END)
    result = func()
    text_area.insert(tk.END, result)

# Create buttons
btn_cancelled = tk.Button(root, text="Percentage Canceled", command=lambda: display_result(calculate_percentage_canceled))
btn_average_stays = tk.Button(root, text="Average Overnight Stays", command=lambda: display_result(calculate_average_stays))
btn_monthly_distribution = tk.Button(root, text="Monthly Booking Distribution", command=lambda: display_result(get_monthly_booking_distribution))
btn_season_distribution = tk.Button(root, text="Season Booking Distribution", command=lambda: display_result(get_season_booking_distribution))
btn_room_distribution = tk.Button(root, text="Room Type Distribution", command=lambda: display_result(get_room_type_distribution))
btn_booking_categories = tk.Button(root, text="Booking Categories", command=lambda: display_result(get_booking_categories))

# Place buttons on the window
btn_cancelled.grid(row=1, column=0, padx=10, pady=5)
btn_average_stays.grid(row=1, column=1, padx=10, pady=5)
btn_monthly_distribution.grid(row=2, column=0, padx=10, pady=5)
btn_season_distribution.grid(row=2, column=1, padx=10, pady=5)
btn_room_distribution.grid(row=3, column=0, padx=10, pady=5)
btn_booking_categories.grid(row=3, column=1, padx=10, pady=5)

# Start the GUI event loop
root.mainloop()
