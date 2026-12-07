# Name: Jaman Potter
# Assignment: Numerology Classes - Test Driver
# Reflection: Share what you liked about this assignment?
# I liked building user input validation routines to ensure robust date and name parsing.
# Share what you struggled with?
# Formatting the date validator to support both slashes and hyphens while enforcing correct length.
# Think back to a previous assignment how could rewrite it to use Python classes?
# I could separate the UI logic (console input/output) from the core processing class into separate files.
# Share exactly 2 things you learned on this assignment:
# 1. Importing custom class definitions across multiple Python script files.
# 2. Leveraging class __str__ methods for clean screen output.

from JP_Numerology import Numerology


def validate_date(sDateJHP: str) -> bool:
    """Validates date format mm-dd-yyyy or mm/dd/yyyy with 8 digits and delimiters."""
    sDateJHP = sDateJHP.strip()
    if len(sDateJHP) != 10:
        return False
    if sDateJHP[2] not in ("-", "/") or sDateJHP[5] not in ("-", "/"):
        return False
    if sDateJHP[2] != sDateJHP[5]:
        return False

    sPartsJHP = sDateJHP.split(sDateJHP[2])
    if len(sPartsJHP) != 3:
        return False

    sMonthJHP, sDayJHP, sYearJHP = sPartsJHP
    if not (sMonthJHP.isdigit() and sDayJHP.isdigit() and sYearJHP.isdigit()):
        return False

    if len(sMonthJHP) != 2 or len(sDayJHP) != 2 or len(sYearJHP) != 4:
        return False

    iMonthJHP = int(sMonthJHP)
    iDayJHP = int(sDayJHP)
    if not (1 <= iMonthJHP <= 12 and 1 <= iDayJHP <= 31):
        return False

    return True


def main():
    # Prompt and validate user name
    while True:
        sNameJHP = input("Enter birth name: ").strip()
        if sNameJHP:
            break
        print("Error: Name cannot be empty. Please try again.")

    # Prompt and validate date of birth
    while True:
        sDOBJHP = input("Enter date of birth (mm-dd-yyyy or mm/dd/yyyy): ").strip()
        if validate_date(sDOBJHP):
            break
        print("Error: Invalid date format. Must be mm-dd-yyyy or mm/dd/yyyy.")

    # Instantiate Numerology object
    oReadingJHP = Numerology(sNameJHP, sDOBJHP)

    print("\n--- Reading Results ---")
    # Output via individual methods
    print(f"Test Name: {oReadingJHP.getName()}")
    print(f"Test DOB: {oReadingJHP.getBirthdate()}")
    print(f"Life Path Number:    {oReadingJHP.getLifePath()}")
    print(f"Birth Day Number:    {oReadingJHP.getBirthDay()}")
    print(f"Attitude Number:     {oReadingJHP.getAttitude()}")
    print(f"Soul Number:         {oReadingJHP.getSoul()}")
    print(f"Personality Number:  {oReadingJHP.getPersonality()}")
    print(f"Power Name Number:   {oReadingJHP.getPowerName()}\n")

    # Output via __str__ method
    print("--- Formatted String Output ---")
    print(oReadingJHP)


if __name__ == "__main__":
    main()
    
