import csv
import datetime


def save_password_to_csv(password, strength, length, has_upper, has_lower, has_numbers, has_symbols):
    file_exists = False
    try:
        with open('password_data.csv', mode='r') as file:
            file_exists = True
    except FileNotFoundError:
        pass

    with open('password_data.csv', mode='a', newline='') as file:
        writer = csv.writer(file)

        if not file_exists:
            writer.writerow(['Date', 'Password', 'Length', 'Strength', 'Uppercase', 'Lowercase', 'Numbers', 'Symbols'])

        writer.writerow([
            datetime.datetime.now().strftime("%d-%m-%Y"),
            password,
            length,
            strength,
            has_upper,
            has_lower,
            has_numbers,
            has_symbols
        ])

    print("✅ Data row saved with headers!")
