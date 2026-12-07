# Name: Jaman Potter
# Assignment: Real Estate and Files
# Reflection: Share what did you liked about this assignment?
# I liked learning how to read real world CSV files into Python and using dictionaries to automatically group, accumulate, and format sales summaries cleanly.
# Share what you struggled with?
# I had to pay close attention to the median calculation logic to make sure the integer division and indexing correctly handled both even and odd dataset lengths.
# Which approach did you use to import the data and why did you choose it?
# I used the standard open() function with readlines() because it loads the raw text rows into a list that can be split using Python string functions.
# How many dictionaries did you use for this assignment?
# I used 3 dictionaries: one for City totals, one for Zip totals, and one for Property Type totals.
# Share exactly 2 things you learned on this assignment:
# 1. How to implement manual median logic using list sorting and index calculation without built in statistical packages.
# 2. How to dynamically accumulate numeric values by unique keys using Python dictionaries.


def getDataInputJHP():
    """Reads RealEstateData.csv, excludes the header row, and returns data records."""
    with open("RealEstateData.csv", "r") as fileInputJHP:
        listRecordsJHP = fileInputJHP.readlines()
    return listRecordsJHP[1:]


def getMedianJHP(listPricesJHP):
    """Sorts prices and computes the median for even or odd list lengths."""
    listPricesJHP.sort()
    iCountJHP = len(listPricesJHP)

    if iCountJHP % 2 == 1:
        fMedianJHP = float(listPricesJHP[iCountJHP // 2])
    else:
        iMidUpperJHP = iCountJHP // 2
        iMidLowerJHP = iMidUpperJHP - 1
        fMedianJHP = (
            listPricesJHP[iMidLowerJHP] + listPricesJHP[iMidUpperJHP]
        ) / 2.0

    return fMedianJHP


def mainJHP():
    # 1. Retrieve file records
    listRecordsJHP = getDataInputJHP()

    # 2. Initialize tracking containers
    listPricesJHP = []
    dictPropertyTypeTotalsJHP = {}
    dictCityTotalsJHP = {}
    dictZipTotalsJHP = {}

    # 3. Extract Columns and accumulate totals
    for sRecordJHP in listRecordsJHP:
        sCleanRecordJHP = sRecordJHP.strip()
        if not sCleanRecordJHP:
            continue

        listFieldsJHP = sCleanRecordJHP.split(",")

        # Field positions from CSV layout:
        # Index 1: City | Index 2: Zip | Index 7: Type | Index 8: Price
        sCityJHP = listFieldsJHP[1].title()
        sZipJHP = listFieldsJHP[2]
        sTypeJHP = listFieldsJHP[7]
        fPriceJHP = float(listFieldsJHP[8])

        # Track prices for overall statistics
        listPricesJHP.append(fPriceJHP)

        # Accumulate totals by Property Type
        if sTypeJHP in dictPropertyTypeTotalsJHP:
            dictPropertyTypeTotalsJHP[sTypeJHP] += fPriceJHP
        else:
            dictPropertyTypeTotalsJHP[sTypeJHP] = fPriceJHP

        # Accumulate totals by City
        if sCityJHP in dictCityTotalsJHP:
            dictCityTotalsJHP[sCityJHP] += fPriceJHP
        else:
            dictCityTotalsJHP[sCityJHP] = fPriceJHP

        # Accumulate totals by Zip
        if sZipJHP in dictZipTotalsJHP:
            dictZipTotalsJHP[sZipJHP] += fPriceJHP
        else:
            dictZipTotalsJHP[sZipJHP] = fPriceJHP

    # 4. Compute overall statistics
    fMinPriceJHP = min(listPricesJHP)
    fMaxPriceJHP = max(listPricesJHP)
    fSumPriceJHP = sum(listPricesJHP)
    fAvgPriceJHP = fSumPriceJHP / len(listPricesJHP)
    fMedianPriceJHP = getMedianJHP(listPricesJHP)

    # 5. Output overall statistics
    print(f"{'Minimum':<15} ${fMinPriceJHP:,.2f}")
    print(f"{'Maximum':<15} ${fMaxPriceJHP:,.2f}")
    print(f"{'Sum':<15} ${fSumPriceJHP:,.2f}")
    print(f"{'Avg':<15} ${fAvgPriceJHP:,.2f}")
    print(f"{'Median':<15} ${fMedianPriceJHP:,.2f}")

    #6. Output Summary by Property Type
    print("\nSummary by Property type:")
    for sTypeKeyJHP, fTypeTotalJHP in dictPropertyTypeTotalsJHP.items():
        print(f"{sTypeKeyJHP:<20} ${fTypeTotalJHP:,.2f}")

    # 7. Output Summary by City
    print("\nSummary by City:")
    for sCityKeyJHP, fCityTotalJHP in dictCityTotalsJHP.items():
        print(f"{sCityKeyJHP:<20} ${fCityTotalJHP:,.2f}")

    # 8. Output Summary by Zip
    print("\nSummary by Zip:")
    for sZipKeyJHP, fZipTotalJHP in dictZipTotalsJHP.items():
        print(f"{sZipKeyJHP:<20} ${fZipTotalJHP:,.2f}")


if __name__ == "__main__":
    mainJHP()
