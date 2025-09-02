from datetime import datetime
import pandas as pd
import numpy as np
import argparse


def main(attendence_path, registration_path, output_path):
    attendence = pd.read_excel(
        attendence_path, dtype={"CUNY EMPLID": str}, parse_dates=[2]
    )
    registration = pd.read_excel(
        registration_path, sheet_name="Confirmed", dtype={"EMPLID": str}
    )

    attendence["CUNY EMPLID"] = attendence["CUNY EMPLID"].str.strip()
    registration["EMPLID"] = registration["EMPLID"].str.strip()

    # print(registration["EMPLID"])
    # print(attendence["CUNY EMPLID"])
    # print(list(filter(None, matches)))
    workshop_dates = registration.columns[30:]

    for workshop_date in workshop_dates:
        registration[workshop_date] = False
        mask = attendence["Start time"].dt.date == workshop_date.date()
        daily_attendence = attendence[mask]

        attended_emplids = daily_attendence["CUNY EMPLID"].tolist()

        attended_mask = registration["EMPLID"].isin(attended_emplids)
        registration.loc[attended_mask, workshop_date] = True

    registration.to_excel(output_path)


if __name__ == "__main__":
    parser: argparse.ArgumentParser = argparse.ArgumentParser()
    parser.add_argument("--attendence_path", type=str)
    parser.add_argument("--registration_path", type=str)
    parser.add_argument("--output-file", type=str)
    args = parser.parse_args()
    attendence_path = (
        "Gen AI Workshop Attendance.xlsx"
        if args.attendence_path is None
        else args.attendence_path
    )
    registration_path = (
        "Gen AI Workshop Series Registration Survey.xlsx"
        if args.registration_path is None
        else args.registration_path
    )
    output_path = (
        "Attendence Confirmed Gen AI Workshop Registration.xlsx"
        if args.output_file is None
        else args.output_file
    )

    main(attendence_path, registration_path, output_path)
