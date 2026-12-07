# Name: Jaman Potter
# Assignment: Numerology Inheritance
# Reflection: Share what you liked about this assignment?
# I enjoyed learning how inheritance works in Python.
# Share what you struggled with?
# Understanding how to use properties and decorators correctly.
# How do decorators help coders?
# Decorators help make Python code easier to use and organize.
# Two things I learned:
# 1. Inheritance allows one class to use features from another.
# 2. @property allows methods to be accessed like attributes.


class Numerology:
    """Class to calculate numerological numbers based on name and birthdate."""

    def __init__(self, sNameJHP: str, sDOBJHP: str):
        self.__sName = sNameJHP.strip()
        self.__sDOB = sDOBJHP.strip()

    # Private Helper Methods
    def __reduce_number(self, iNumJHP: int) -> int:
        """Continuously sums the digits of an integer until a single digit (1-9) remains."""
        while iNumJHP > 9:
            iTotalJHP = 0
            for sDigitJHP in str(iNumJHP):
                iTotalJHP += int(sDigitJHP)
            iNumJHP = iTotalJHP
        return iNumJHP

    def __letter_value(self, sCharJHP: str) -> int:
        """Converts a letter to its numerology digit value based on the conversion grid."""
        sCharJHP = sCharJHP.upper()
        dGridJHP = {
            "A": 1, "J": 1, "S": 1,
            "B": 2, "K": 2, "T": 2,
            "C": 3, "L": 3, "U": 3,
            "D": 4, "M": 4, "V": 4,
            "E": 5, "N": 5, "W": 5,
            "F": 6, "O": 6, "X": 6,
            "G": 7, "P": 7, "Y": 7,
            "H": 8, "Q": 8, "Z": 8,
            "I": 9, "R": 9
        }
        return dGridJHP.get(sCharJHP, 0)

    # Public Getters & Calculators
    # JHP - Name Property
    @property
    def Name(self) -> str:
        return self.__sName
    # JHP - Birthdate Property
    @property
    def Birthdate(self) -> str:
        return self.__sDOB

    # JHP - LifePath Property
    @property
    def LifePath(self) -> int:
        """Sum of all digits in the birth date, reduced to a single digit."""
        iSumJHP = sum(int(sCharJHP) for sCharJHP in self.__sDOB if sCharJHP.isdigit())
        return self.__reduce_number(iSumJHP)

    # JHP - BirthDay Property
    @property
    def BirthDay(self) -> int:
        """Extraction and reduction of the day digits from the birth date."""
        sCleanDOBJHP = self.__sDOB.replace("/", "-")
        sDayJHP = sCleanDOBJHP.split("-")[1]
        iSumJHP = sum(int(sDigitJHP) for sDigitJHP in sDayJHP if sDigitJHP.isdigit())
        return self.__reduce_number(iSumJHP)

    # JHP - Attitude Property
    @property
    def Attitude(self) -> int:
        """Sum of birth month and birth day digits, reduced to a single digit."""
        sCleanDOBJHP = self.__sDOB.replace("/", "-")
        sPartsJHP = sCleanDOBJHP.split("-")
        sMonthDayJHP = sPartsJHP[0] + sPartsJHP[1]
        iSumJHP = sum(int(sDigitJHP) for sDigitJHP in sMonthDayJHP if sDigitJHP.isdigit())
        return self.__reduce_number(iSumJHP)

    # JHP - Soul Property
    @property
    def Soul(self) -> int:
        """Sum of values for all vowels in the name, reduced to a single digit."""
        sVowelsJHP = "AEIOU"
        iSumJHP = sum(self.__letter_value(cJHP) for cJHP in self.__sName if cJHP.upper() in sVowelsJHP)
        return self.__reduce_number(iSumJHP)

    # JHP - Personality Property
    @property
    def Personality(self) -> int:
        """Sum of values for all consonants in the name, reduced to a single digit."""
        sVowelsJHP = "AEIOU"
        iSumJHP = sum(self.__letter_value(cJHP) for cJHP in self.__sName if cJHP.isalpha() and cJHP.upper() not in sVowelsJHP)
        return self.__reduce_number(iSumJHP)

    # JHP - PowerName Property
    @property
    def PowerName(self) -> int:
        """Sum of Soul Number and Personality Number, reduced to a single digit."""
        iTotalJHP = self.Soul + self.Personality
        return self.__reduce_number(iTotalJHP)

    # JHP - Display Numerology Results
    def __str__(self) -> str:
        """Returns the formatted client reading string."""
        return (
            f"Client Name: {self.Name.upper()}\n"
            f"Client DOB: {self.Birthdate}\n"
            f"Life Path: {self.LifePath}\n"
            f"Attitude: {self.Attitude}\n"
            f"Birthday: {self.BirthDay}\n"
            f"Personality: {self.Personality}\n"
            f"Power Name: {self.PowerName}\n"
            f"Soul: {self.Soul}"
        )

    

# JHP - Inherited Numerology Class
class NumerologyLifePathDetails(Numerology):
    def __init__(self, sNameJHP, sDOBJHP):
        super().__init__(sNameJHP, sDOBJHP)

    # JHP - Life Path Description Property
    @property
    def LifePathDescription(self):
        descriptions_JHP = {
            1: "The Independent: Wants to work/think for themselves",
            2: "The Mediator: Avoids conflict and wants love and harmony",
            3: "The Performer: Likes music, art and to perform or get attention",
            4: "The Teacher/Truth Seeker: Is meant to be a teacher or mentor and is truthful",
            5: "The Adventurer: Likes to travel and meet others, often an extrovert",
            6: "The Inner Child: Is meant to be a parent and/or one that is young at heart",
            7: "The Naturalist: Enjoys nature and water and alternative life paths, open to spirituality",
            8: "The Executive: Gravitates to money and power",
            9: "The Humanitarian: Helps others and/or experiences pain and learns the hard way",
        }

        return descriptions_JHP.get(self.LifePath, "Unknown Life Path")
