# Gen AI Workshop Attendance Tracker

A Python tool for tracking and matching attendance records with registration data for CUNY's Generative AI Workshop series.

## Overview

This project automates the process of cross-referencing workshop attendance records with registration data to create a comprehensive attendance report. It matches participants using their CUNY EMPLID and marks attendance for each workshop date.

## Features

- Matches attendance records with registration data using CUNY EMPLID
- Tracks attendance across multiple workshop dates
- Handles data cleaning (removes whitespace, ensures proper data types)
- Outputs a comprehensive Excel file with attendance status for each workshop date
- Supports custom file paths via command-line arguments

## Requirements
- Python 3.13+
- pandas
- numpy
- openpyxl

## Installation

1. Clone or download this project
2. Install dependencies using one of the following methods:

```bash
# Using uv (recommended)
uv sync

# Using pip with requirements.txt
pip install -r requirements.txt

# Or install individual packages
pip install pandas numpy openpyxl
```

## File Structure

The tool expects the following Excel files:

1. **Attendance File** (`Gen AI Workshop Attendance.xlsx`)
   - Contains actual attendance records
   - Must have columns: `CUNY EMPLID`, `Start time`
   - `Start time` should be in datetime format

2. **Registration File** (`Gen AI Workshop Series Registration Survey.xlsx`)
   - Contains registration data on the "Confirmed" sheet
   - Must have columns: `EMPLID`, `Name`, and workshop date columns
   - Workshop date columns should be at positions 30+ (columns AE onwards)

## Usage

### Basic Usage (Default Files)

```bash
python main.py
```

This will use the default files:
- Input: `Gen AI Workshop Attendance.xlsx`
- Registration: `Gen AI Workshop Series Registration Survey.xlsx`
- Output: `Attendence Confirmed Gen AI Workshop Registration.xlsx`

### Custom File Paths

```bash
python main.py --attendence_path "path/to/attendance.xlsx" \
               --registration_path "path/to/registration.xlsx" \
               --output-file "path/to/output.xlsx"
```

### Command Line Arguments

- `--attendence_path`: Path to the attendance Excel file
- `--registration_path`: Path to the registration Excel file  
- `--output-file`: Path for the output Excel file

## Output Format

The output Excel file contains the original registration data with additional boolean columns for each workshop date:
- `True`: Person attended that workshop session
- `False`: Person was registered but did not attend

## Example

```bash
# Process attendance with custom files
python main.py --attendence_path "data/july_attendance.xlsx" \
               --registration_path "data/registrations.xlsx" \
               --output-file "reports/july_attendance_report.xlsx"
```

## Development

This project uses:
- **uv** for dependency management
- **pandas** for Excel file processing and data manipulation
- **openpyxl** for Excel file I/O
- **numpy** for data operations