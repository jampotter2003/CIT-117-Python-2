# Name: Jaman Heniel Potter (JHP)
# Assignment: SQL and Python
# Reflection (complete in your own words after running the program):
# What I liked: I liked learning how Python and SQL work together and how I can use both to create a database and organize information.
# What I struggled with: I struggled a little with understanding how to connect all three tables and compare the employee's earnings to the minimum amount required for each year.
# DDL and DML and how I used them: DDL is used to create and define the structure of a database. I used CREATE TABLE to create the three tables and INSERT to add the information from the text files into the tables.
# How SQL SELECT joins work in my code: I used INNER JOIN to connect the Employee and Pay tables using EmployeeID. I then connected the Pay and SocialSecurityMin tables using the Year column. This allowed me to compare the earnings to the minimum amount and display Yes or No for each year.
# Two things I learned:
# 1. I learned how to import information from text files
# 2. I learned how to join multiple SQL tables and compare information from different tables.

import sqlite3
import csv
from pathlib import Path


def readFileJHP(strFileJHP):
    # Read the CSV text file without its header.
    pathFileJHP = Path(__file__).resolve().parent / strFileJHP
    if not pathFileJHP.exists():
        pathFileJHP = pathFileJHP.with_name(pathFileJHP.stem + '(1).txt')
    with pathFileJHP.open('r', newline='', encoding='utf-8-sig') as fileDataJHP:
        readerDataJHP = csv.reader(fileDataJHP)
        next(readerDataJHP)
        return [rowJHP for rowJHP in readerDataJHP if rowJHP]


def main():
    pathDatabaseJHP = Path(__file__).resolve().parent / 'JHP_Retirement.db'
    connJHP = sqlite3.connect(pathDatabaseJHP)
    try:
        curJHP = connJHP.cursor()

        # Part 1: Create the three tables using DDL.
        curJHP.execute('''CREATE TABLE IF NOT EXISTS Employee (
            EmployeeID INTEGER PRIMARY KEY, Name TEXT NOT NULL)''')
        curJHP.execute('''CREATE TABLE IF NOT EXISTS Pay (
            EmployeeID INTEGER, Year INTEGER, Earnings REAL,
            PRIMARY KEY (EmployeeID, Year))''')
        curJHP.execute('''CREATE TABLE IF NOT EXISTS SocialSecurityMin (
            Year INTEGER PRIMARY KEY, Minimum REAL)''')

         # Import records using DML. Primary keys and INSERT OR IGNORE
        # prevent duplicate records when the program is run again.
        curJHP.executemany('INSERT OR IGNORE INTO Employee VALUES (?, ?)',
                           readFileJHP('Employee.txt'))
        curJHP.executemany('INSERT OR IGNORE INTO Pay VALUES (?, ?, ?)',
                           readFileJHP('Pay.txt'))
        curJHP.executemany('INSERT OR IGNORE INTO SocialSecurityMin VALUES (?, ?)',
                           readFileJHP('SocialSecurityMinimum.txt'))
        connJHP.commit()

        # Part 2: Join the three tables and report qualifying years.
        curJHP.execute('''SELECT Employee.Name, Pay.Year, Pay.Earnings,
                                 SocialSecurityMin.Minimum
                          FROM Employee
                          INNER JOIN Pay ON Employee.EmployeeID = Pay.EmployeeID
                          INNER JOIN SocialSecurityMin ON Pay.Year = SocialSecurityMin.Year
                          ORDER BY Employee.Name, Pay.Year''')

        print(f"{'Employee Name':<20}{'Year':<8}{'Earnings':>15}{'Minimum':>15} {'Include'}")
        for strNameJHP, intYearJHP, fltEarningsJHP, fltMinimumJHP in curJHP:
            if fltEarningsJHP >= fltMinimumJHP:
                strIncludeJHP = 'Yes'
            else:
                strIncludeJHP = 'No'
            print(f'{strNameJHP:<20}{intYearJHP:<8}{fltEarningsJHP:>15,.2f}{fltMinimumJHP:>15,.2f} {strIncludeJHP}')
    finally:
        connJHP.close()


if __name__ == '__main__':
    main()
