import tkinter as tk
from tkinter import filedialog, scrolledtext
import pandas as pd
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
import mysql.connector
from mysql.connector import errorcode

# Function to create and initialize the MySQL database
def init_db():
    try:
        print("Trying to connect to MySQL server...")
        conn = mysql.connector.connect(
            host="your_host",  # Replace with your host
            user="your_username",  # Replace with your MySQL username
            password="your_password"  # Replace with your MySQL password
        )
        cursor = conn.cursor()
        
        # Create database if it does not exist
        cursor.execute("CREATE DATABASE IF NOT EXISTS hotel_booking_analysis")
        cursor.execute("USE hotel_booking_analysis")
        
        # Create tables if they do not exist
        cursor.execute('''CREATE TABLE IF NOT EXISTS booking_analysis (
                          id INT AUTO_INCREMENT PRIMARY KEY,
                          percentage_canceled FLOAT,
                          average_stays FLOAT)''')
        
        cursor.execute('''CREATE TABLE IF NOT EXISTS booking_distribution (
                          id INT AUTO_INCREMENT PRIMARY KEY,
                          month VARCHAR(255),
                          count INT)''')
        
        cursor.execute('''CREATE TABLE IF NOT EXISTS season_distribution (
                          id INT AUTO_INCREMENT PRIMARY KEY,
                          season VARCHAR(255),
                          count INT)''')
        
        cursor.execute('''CREATE TABLE IF NOT EXISTS room_type_distribution (
                          id INT AUTO_INCREMENT PRIMARY KEY,
                          room_type VARCHAR(255),
                          count INT)''')
        
        cursor.execute('''CREATE TABLE IF NOT EXISTS booking_categories (
                          id INT AUTO_INCREMENT PRIMARY KEY,
                          category VARCHAR(255),
                          count INT)''')
        
        conn.commit()
        print("Connected and initialized the database successfully.")
    except mysql.connector.Error as err:
        if err.errno == errorcode.ER_ACCESS_DENIED_ERROR:
            print("Something is wrong with your user name or password")
        elif err.errno == errorcode.ER_BAD_DB_ERROR:
            print("Database does not exist")
        else:
            print(f"Error: {err}")
    finally:
        if 'conn' in locals() and conn.is_connected():
            cursor.close()
            conn.close()

# Function to insert booking analysis results into the database
def insert_booking_analysis(percentage_canceled, average_stays):
    try:
        conn = mysql.connector.connect(
            host="your_host",
            user="your_username",
            password="your_password",
            database="hotel_booking_analysis"
        )
        cursor = conn.cursor()
        
        cursor.execute('''INSERT INTO booking_analysis (percentage_canceled, average_stays)
                          VALUES (%s, %s)''', (percentage_canceled, average_stays))
        
        conn.commit()
    except mysql.connector.Error as err:
        print(f"Error: {err}")
    finally:
        if 'conn' in locals() and conn.is_connected():
            cursor.close()
            conn.close()

# Function to insert monthly distribution into the database
def insert_monthly_distribution(monthly_distribution):
    try:
        conn = mysql.connector.connect(
            host="your_host",
            user="your_username",
            password="your_password",
            database="hotel_booking_analysis"
        )
        cursor = conn.cursor()
        
        for month, count in monthly_distribution.items():
            cursor.execute('''INSERT INTO booking_distribution (month, count)
                              VALUES (%s, %s)''', (month, count))
        
        conn.commit()
    except mysql.connector.Error as err:
        print(f"Error: {err}")
    finally:
        if 'conn' in locals() and conn.is_connected():
            cursor.close()
            conn.close()

# Function to insert season distribution into the database
def insert_season_distribution(season_distribution):
    try:
        conn = mysql.connector.connect(
            host="your_host",
            user="your_username",
            password="your_password",
            database="hotel_booking_analysis"
        )
        cursor = conn.cursor()
        
        for season, count in season_distribution.items():
            cursor.execute('''INSERT INTO season_distribution (season, count)
                              VALUES (%s, %s)''', (season, count))
        
        conn.commit()
    except mysql.connector.Error as err:
        print(f"Error: {err}")
    finally:
        if 'conn' in locals() and conn.is_connected():
            cursor.close()
            conn.close()

# Function to insert room type distribution into the database
def insert_room_type_distribution(room_type_distribution):
    try:
        conn = mysql.connector.connect(
            host="your_host",
            user="your_username",
            password="your_password",
            database="hotel_booking_analysis"
        )
        cursor = conn.cursor()
        
        for room_type, count in room_type_distribution.items():
            cursor.execute('''INSERT INTO room_type_distribution (room_type, count)
                              VALUES (%s, %s)''', (room_type, count))
        
        conn.commit()
    except mysql.connector.Error as err:
        print(f"Error: {err}")
    finally:
        if 'conn' in locals() and conn.is_connected():
            cursor.close()
            conn.close()

# Function to insert booking categories into the database
def insert_booking_categories(num_families, num_couples, num_single_travelers):
    try:
        conn = mysql.connector.connect(
            host="your_host",
            user="your_username",
            password="your_password",
            database="hotel_booking_analysis"
        )
        cursor = conn.cursor()
        
        cursor.execute('''INSERT INTO booking_categories (category, count)
                          VALUES (%s, %s)''', ('Families', num_families))
        cursor.execute('''INSERT INTO booking_categories (category, count)
                          VALUES (%s, %s)''', ('Couples', num_couples))
        cursor.execute('''INSERT INTO booking_categories (category, count)
                          VALUES (%s, %s)''', ('Single Travelers', num_single_travelers))
        
        conn.commit()
    except mysql.connector.Error as err:
        print(f"Error: {err}")
    finally:
        if 'conn' in locals() and conn.is_connected():
            cursor.close()
            conn.close()

# Function to load CSV file using a file dialog
def load_file():
    file_path = filedialog.askopenfilename(title="Select CSV file", filetypes=[("CSV files", "*.csv")])
    if file_path:
        process_file(file_path)

# Function to process the selected file and display results
def process_file(file_path):
    try:
        df = pd.read_csv(file_path)
        
        # Perform the calculations and display results
        def calculate_percentage_canceled():
            percentage_canceled = (df['is_canceled'].sum() / len(df)) * 100
            return f"Percentage of canceled bookings: {percentage_canceled:.2f}%", percentage_canceled

        def calculate_average_stays():
            df['total_stays'] = df['stays_in_weekend_nights'] + df['stays_in_week_nights']
            average_stays = df['total_stays'].mean()
            return f"Average number of overnight stays: {average_stays:.2f}", average_stays

        def get_monthly_booking_distribution():
            df['reservation_status_date'] = pd.to_datetime(df['reservation_status_date'])
            df['reservation_month'] = df['reservation_status_date'].dt.month
            monthly_distribution = df['reservation_month'].value_counts().sort_index()
            monthly_distribution.index = monthly_distribution.index.map({
                1: 'January', 2: 'February', 3: 'March', 4: 'April', 5: 'May', 6: 'June',
                7: 'July', 8: 'August', 9: 'September', 10: 'October', 11: 'November', 12: 'December'
            })
            return "Booking distribution per month:\n" + monthly_distribution.to_string(), monthly_distribution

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
            return "Booking distribution per season:\n" + season_distribution.to_string(), season_distribution

        def get_room_type_distribution():
            room_type_distribution = df['reserved_room_type'].value_counts()
            return "Distribution per room type:\n" + room_type_distribution.to_string(), room_type_distribution

        def get_booking_categories():
            families = df[(df['adults'] >= 1) & ((df['children'] > 0) | (df['babies'] > 0))]
            couples = df[(df['adults'] == 2) & (df['children'] == 0) & (df['babies'] == 0)]
            single_travelers = df[(df['adults'] == 1) & (df['children'] == 0) & (df['babies'] == 0)]
            
            num_families = len(families)
            num_couples = len(couples)
            num_single_travelers = len(single_travelers)
            
            return (f"Number of bookings made by families: {num_families}\n"
                    f"Number of bookings made by couples: {num_couples}\n"
                    f"Number of bookings made by single travelers: {num_single_travelers}"), (num_families, num_couples, num_single_travelers)

        # Function to display text result based on button click
        def display_text_result(func):
            text_area.delete(1.0, tk.END)
            result, _ = func()
            text_area.insert(tk.END, result)

        # Function to display histogram based on button click
        def display_histogram(func):
            _, distribution = func()
            fig, ax = plt.subplots()
            distribution.plot(kind='bar', ax=ax)
            canvas = FigureCanvasTkAgg(fig, master=root)
            canvas.draw()
            canvas.get_tk_widget().grid(row=0, column=2, rowspan=6)

        # Additional function to display the histogram for booking categories
        def display_booking_categories_histogram():
            _, (num_families, num_couples, num_single_travelers) = get_booking_categories()
            categories = ['Families', 'Couples', 'Single Travelers']
            values = [num_families, num_couples, num_single_travelers]
            
            fig, ax = plt.subplots()
            ax.bar(categories, values)
            canvas = FigureCanvasTkAgg(fig, master=root)
            canvas.draw()
            canvas.get_tk_widget().grid(row=0, column=2, rowspan=6)

        # Process the file and display results
        percentage_canceled_text, percentage_canceled = calculate_percentage_canceled()
        average_stays_text, average_stays = calculate_average_stays()
        monthly_distribution_text, monthly_distribution = get_monthly_booking_distribution()
        season_distribution_text, season_distribution = get_season_booking_distribution()
        room_type_distribution_text, room_type_distribution = get_room_type_distribution()
        booking_categories_text, (num_families, num_couples, num_single_travelers) = get_booking_categories()

        # Insert results into the database
        insert_booking_analysis(percentage_canceled, average_stays)
        insert_monthly_distribution(monthly_distribution)
        insert_season_distribution(season_distribution)
        insert_room_type_distribution(room_type_distribution)
        insert_booking_categories(num_families, num_couples, num_single_travelers)

        # Create the main window
        root = tk.Tk()
        root.title("Hotel Booking Analysis")

        # Create a scrolled text area
        text_area = scrolledtext.ScrolledText(root, wrap=tk.WORD, width=80, height=20)
        text_area.grid(row=0, column=0, padx=10, pady=10, columnspan=2)

        # Create buttons
        btn_cancelled = tk.Button(root, text="Percentage Canceled", command=lambda: display_text_result(calculate_percentage_canceled))
        btn_average_stays = tk.Button(root, text="Average Overnight Stays", command=lambda: display_text_result(calculate_average_stays))
        btn_monthly_distribution = tk.Button(root, text="Monthly Booking Distribution", command=lambda: display_text_result(get_monthly_booking_distribution))
        btn_season_distribution = tk.Button(root, text="Season Booking Distribution", command=lambda: display_text_result(get_season_booking_distribution))
        btn_room_distribution = tk.Button(root, text="Room Type Distribution", command=lambda: display_text_result(get_room_type_distribution))
        btn_booking_categories = tk.Button(root, text="Booking Categories", command=lambda: display_text_result(get_booking_categories))

        btn_monthly_histogram = tk.Button(root, text="Monthly Booking Histogram", command=lambda: display_histogram(get_monthly_booking_distribution))
        btn_season_histogram = tk.Button(root, text="Season Booking Histogram", command=lambda: display_histogram(get_season_booking_distribution))
        btn_room_histogram = tk.Button(root, text="Room Type Histogram", command=lambda: display_histogram(get_room_type_distribution))
        btn_booking_categories_histogram = tk.Button(root, text="Booking Categories Histogram", command=display_booking_categories_histogram)

        # Place buttons on the window
        btn_cancelled.grid(row=1, column=0, padx=10, pady=5)
        btn_average_stays.grid(row=1, column=1, padx=10, pady=5)
        btn_monthly_distribution.grid(row=2, column=0, padx=10, pady=5)
        btn_season_distribution.grid(row=2, column=1, padx=10, pady=5)
        btn_room_distribution.grid(row=3, column=0, padx=10, pady=5)
        btn_booking_categories.grid(row=3, column=1, padx=10, pady=5)

        btn_monthly_histogram.grid(row=4, column=0, padx=10, pady=5)
        btn_season_histogram.grid(row=4, column=1, padx=10, pady=5)
        btn_room_histogram.grid(row=5, column=0, padx=10, pady=5)
        btn_booking_categories_histogram.grid(row=5, column=1, padx=10, pady=5)

        # Start the GUI event loop
        root.mainloop()

    except Exception as e:
        print(f"Error: {e}")

# Initialize the database
init_db()

# Create the initial window with a button to load the CSV file
root = tk.Tk()
root.title("Load Hotel Booking CSV")

btn_load_file = tk.Button(root, text="Load CSV File", command=load_file)
btn_load_file.pack(pady=20)

root.mainloop()
