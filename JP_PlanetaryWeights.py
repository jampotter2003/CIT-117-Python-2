# Name: Jaman Potter
# Assignment: Planetary Weights Dictionaries
# Reflection: Share what you liked about this assignment?
# I liked learning how to store and retrieve data across program runs using pickling.
# Share what you struggled with?
# Formatting the nested dictionaries and validating user input.
# How did you like working with dictionaries and pickling concepts?
# Dictionaries made looking up planet factors much cleaner than using separate variables.
# Share exactly 2 things you learned on this assignment:
# 1. How to serialize Python dictionaries into a binary database file using pickle.
# 2. How to use try/except blocks to handle file not found errors and invalid number inputs.

import pickle

def main():
    # 1. Define conversion factors dictionary
    # Note: Saturn factor is 0.93 and Uranus is 0.92 per assignment instructions
    dictPlanetsJP = {
        "Mercury": 0.38,
        "Venus": 0.91,
        "our Moon": 0.165,
        "Mars": 0.38,
        "Jupiter": 2.34,
        "Saturn": 0.93,
        "Uranus": 0.92,
        "Neptune": 1.12,
        "Pluto": 0.066
    }

    # 2. Open and load the Pickling file (using initials JP)
    sDbFileNameJP = "jpPlanetaryWeights.db"
    dictPlanetHistoryJP = {}

    try:
        with open(sDbFileNameJP, "rb") as dbFileJP:
            dictPlanetHistoryJP = pickle.load(dbFileJP)
    except (FileNotFoundError, EOFError):
        dictPlanetHistoryJP = {}

    # 3. Prompt user if they wish to see history
    sSeeHistoryJP = input("Would you like to see the history y/n: ").strip().lower()
    if sSeeHistoryJP == "y":
        for sPersonJP, dictWeightsJP in dictPlanetHistoryJP.items():
            print(f"\n{sPersonJP}, here are your weights on our Solar System's planets.")
            for sPlanetJP, fWeightJP in dictWeightsJP.items():
                print(f"Weight on {sPlanetJP:<11}: {fWeightJP:10.2f}")

    # 4. Main loop for entering people and weights
    while True:
        sNameEnteredJP = input("What is your name (enter key to quit): ").strip()

        # Blank entry exits the loop
        if sNameEnteredJP == "":
            break

        # Check if name already exists (case-insensitive check)
        if any(sSavedNameJP.lower() == sNameEnteredJP.lower() for sSavedNameJP in dictPlanetHistoryJP):
            print(f"{sNameEnteredJP} is already in the history file.")
            continue

        # Loop until valid numeric weight is entered
        while True:
            try:
                fWeightEnteredJP = float(input("What is your weight: "))
                break
            except ValueError:
                print("Invalid input. Please enter a valid numeric weight.")

        # Dictionary to store this person's caculated weights
        dictPersonWeightsJP = {}

        print(f"{sNameEnteredJP}, here are your weights on our Solar System's planets.")
        for sPlanetNameJP, fFactorJP in dictPlanetsJP.items():
            fCalcWeightJP = fWeightEnteredJP * fFactorJP
            dictPersonWeightsJP[sPlanetNameJP] = fCalcWeightJP
            print(f"Weight on {sPlanetNameJP:<11}: {fCalcWeightJP:10.2f}")

        # Add person to overall history dictionary
        dictPlanetHistoryJP[sNameEnteredJP] = dictPersonWeightsJP

    #5. Save updated history to the pickle file before main ends
    with open(sDbFileNameJP, "wb") as dbFileJP:
        pickle.dump(dictPlanetHistoryJP, dbFileJP)

# Call main function
if __name__ == "__main__":
    main()
