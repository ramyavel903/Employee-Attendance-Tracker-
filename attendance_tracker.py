
import os

attendance_file = 'attendance_records.txt'

# Number of days in a month
DAYS_IN_MONTH = 30


def read_attendance():
    if not os.path.exists(attendance_file):
        return {}

    with open(attendance_file, 'r') as file:
        records = {}

        for line in file:
            name, attendance = line.strip().split(':')
            attendance = attendance.split(',')
            records[name] = attendance

        return records


def write_attendance(records):
    """Writes attendance records to a text file."""

    with open(attendance_file, 'w') as file:
        for name, attendance in records.items():
            file.write(f"{name}:{','.join(attendance)}\n")


def initialize_attendance_for_new_employee(name, records):
    """Initialize attendance for a new employee."""

    records[name] = ['Absent'] * DAYS_IN_MONTH


def record_attendance(name, day, status, records):
    """Records attendance for a specific day."""

    if name not in records:
        initialize_attendance_for_new_employee(name, records)

    if 1 <= day <= DAYS_IN_MONTH:
        records[name][day - 1] = status
    else:
        print(f"Invalid day! Enter a day between 1 and {DAYS_IN_MONTH}.")


def generate_monthly_summary(records):
    """Generates monthly attendance summary."""

    print("\nMonthly Attendance Summary:")

    for name, attendance in records.items():
        total_days = len(attendance)
        present_days = attendance.count('Present')
        absent_days = attendance.count('Absent')

        percentage = (present_days / total_days) * 100 if total_days > 0 else 0

        print(
            f"{name}: {present_days}/{total_days} days present "
            f"({percentage:.2f}% attendance)"
        )


def display_menu():
    """Displays menu options."""

    print("\nEmployee Attendance Tracker")
    print("1. Record Attendance for a Day")
    print("2. View Monthly Summary")
    print("3. Exit")


def main():
    """Main function to run the attendance tracker."""

    records = read_attendance()

    while True:
        display_menu()

        choice = input("Enter your choice: ").strip()

        if choice == '1':
            name = input("Enter employee name: ").strip()

            try:
                day = int(input(f"Enter day (1-{DAYS_IN_MONTH}): ").strip())
            except ValueError:
                print("Invalid day! Please enter a number.")
                continue

            status = input(
                "Enter attendance status (Present/Absent): "
            ).strip().capitalize()

            if status not in ['Present', 'Absent']:
                print("Invalid status. Please enter 'Present' or 'Absent'.")
                continue

            record_attendance(name, day, status, records)
            write_attendance(records)

            if 1 <= day <= DAYS_IN_MONTH:
                print(f"Attendance for {name} on day {day} recorded as {status}.")

        elif choice == '2':
            generate_monthly_summary(records)

        elif choice == '3':
            print("Exiting... Saving attendance data.")
            write_attendance(records)
            break

        else:
            print("Invalid choice! Please select 1, 2, or 3.")


if __name__ == '__main__':
    main()
