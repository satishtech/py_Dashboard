from openpyxl import Workbook, load_workbook
import os
from datetime import datetime

EXCEL_FILE = "data/discussions.xlsx"

def create_excel():
    """
    Creates the Excel file with headers if it doesn't exist.
    """

    if not os.path.exists(EXCEL_FILE):

        workbook = Workbook()

        sheet = workbook.active

        sheet.title = "Discussions"

        sheet.append([
            "Date",
            "Time",
            "Name",
            "Comment"
        ])

        workbook.save(EXCEL_FILE)


def save_comment(name, comment):
    """
    Saves a discussion into the Excel file.
    """

    workbook = load_workbook(EXCEL_FILE)

    sheet = workbook["Discussions"]

    current_date = datetime.now().strftime("%d-%b-%Y")
    current_time = datetime.now().strftime("%I:%M %p")

    sheet.append([
        current_date,
        current_time,
        name,
        comment
    ])

    workbook.save(EXCEL_FILE)

def read_comments():
    """
    Reads all discussions from the Excel file.
    """

    workbook = load_workbook(EXCEL_FILE)

    sheet = workbook["Discussions"]

    discussions = []

    for row in sheet.iter_rows(min_row=2, values_only=True):

        discussions.append({
            "date": row[0],
            "time": row[1],
            "name": row[2],
            "comment": row[3]
        })

    workbook.close()

    return discussions