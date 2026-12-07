# Name: Jaman Potter
# Assignment: Password Validator
# Reflection: Share what did you like about this assignment?
# I liked building a real password checker that actually feels like security tools used today.
# Share what you struggled with?
# Tracking repeated characters and counting duplicates without printing them twice.
# How did you write your code to be efficient and reduce redudancy?
# I checked character types in one loop and used boolean flags.
# Share exactly 2 things you learned on this assignment:
# 1. Using string methods like .startswith(), .isupper(), and .isdigit().
# 2. Extracting initials using string splitting and indexing.

def main():
    # Prompt for user name (Step 2)
    sNameJHP = input("Enter full name such as John Smith:")

    # Extract first and last initials (Step 5)
    sNamePartsJHP = sNameJHP.split()
    sInitialsJHP = (sNamePartsJHP[0][0] + sNamePartsJHP[1][0]).upper()

    # Loop until valid password entered (Step 3)
    while True:
        # Prompt for password (Step 4)
        sPasswordJHP = input("Enter new password: ")

        # Track if password is valid
        bIsValidJHP = True

        # Check length (Step 6)
        if len(sPasswordJHP) < 8 or len(sPasswordJHP) > 12:
            print("Password must be between 8 and 12 characters")
            bIsValidJHP = False

        # Check start with Pass (Step 7)
        if sPasswordJHP.lower().startswith("pass"):
            print("Password can't start with Pass.")
            bIsValidJHP = False

        # Flags for character types (Steps 8-11)
        bHasUpperJHP = False
        bHasLowerJHP = False
        bHasDigitJHP = False
        bHasSpecialJHP = False
        sSpecialCharsJHP = "_!@#$%^"

        # Check each character
        for sCharJHP in sPasswordJHP:
            if sCharJHP.isupper():
                bHasUpperJHP = True
            if sCharJHP.islower():
                bHasLowerJHP = True
            if sCharJHP.isdigit():
                bHasDigitJHP = True
            if sCharJHP in sSpecialCharsJHP:
                bHasSpecialJHP = True

        # Output character type errors
        if not bHasUpperJHP:
            print("Password must contain at least 1 uppercase letter")
            bIsValidJHP = False

        if not bHasLowerJHP:
            print("Password must contain at least 1 lowercase letter")
            bIsValidJHP = False

        if not bHasDigitJHP:
            print("Password must contain at least 1 number")
            bIsValidJHP = False

        if not bHasSpecialJHP:
            print("Password must contain at least 1 of these special characters: !_@#$%^")
            bIsValidJHP = False

        # Check for initials (step 12)
        if sInitialsJHP.lower() in sPasswordJHP.lower():
            print("Password must not contain user initials.")
            bIsValidJHP = False

        # Check for repeating characters (Step 13)
        sLowerPassJHP = sPasswordJHP.lower()
        sPrintedCharsJHP = ""
        bHasDuplicatesJHP = False

        for sCharJHP in sLowerPassJHP:
            iCountJHP = sLowerPassJHP.count(sCharJHP)
            if iCountJHP > 1 and sCharJHP not in sPrintedCharsJHP:
                if not bHasDuplicatesJHP:
                    print("These characters appear more than once:")
                    bHasDuplicatesJHP = True
                print(f"{sCharJHP}: {iCountJHP} times")
                sPrintedCharsJHP += sCharJHP
                bIsValidJHP = False

        # Check overall validity (Step 14)
        if bIsValidJHP:
            print("Password is valid and OK to use.")
            break

# Call main function (Step 15)
main()


                    
                

        
            
    


