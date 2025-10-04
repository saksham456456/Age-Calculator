from datetime import date

try:
    # Ask user for birth date
    year = int(input("What year were you born? (e.g., 2005): "))
    month = int(input("What month were you born? (1 to 12): "))
    day = int(input("What day were you born? (1 to 31): "))

    birth_date = date(year, month, day)
    today = date.today()

    if birth_date > today:
        print("LOL You can’t be born in the future. Please check your date.")
    else:
        # Calculate differences
        years = today.year - birth_date.year
        months = today.month - birth_date.month
        days = today.day - birth_date.day

        # Adjust days and months if negative
        if days < 0:
            months -= 1
            days += 30  # rough approximation

        if months < 0:
            years -= 1
            months += 12

        print(f"\nYou were born on {birth_date.strftime('%B %d, %Y')}.")
        print(f"You are {years} years, {months} months, and {days} days old!")

except ValueError:
    print("Please enter only numbers, like 2005, 10, or 4.")
except OverflowError:
    print("The date you typed seems too far away. Try a real date.")
except Exception as e:
    print("Something went wrong. Please try again.")
    print("Error details:", e)
