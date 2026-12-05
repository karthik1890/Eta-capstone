# EcoTrack – Smart Waste Management System

## Project description
EcoTrack is a simple web application for reporting waste and managing collection requests. Users can submit the type and location of waste, estimate its quantity, and choose a preferred collection date. An administrator can monitor requests, update their status, and view basic charts.

## Front end and back end
- **Front end:** `app.py` — Streamlit pages, forms, tables, charts, and navigation.
- **Back end:** `backend.py` — functions to create, read, update, delete, summarize, and export waste reports.
- **Database layer:** `database.py` — creates and connects to the local SQLite database.
- **Database file:** `ecotrack.db` — generated automatically the first time the app runs.

## Features
- Submit a waste collection request.
- Select waste category, location, estimated quantity, and preferred date.
- Receive a unique request ID.
- Search and filter requests.
- Track Pending, In Progress, and Completed status.
- Admin dashboard with category and status charts.
- Update or delete requests.
- Export records as CSV.

## Technology
Python, Streamlit, SQLite, Pandas, and Plotly.

## Run in VS Code on Windows
1. Extract the ZIP file.
2. Open the `Smart_Waste_Management_System` folder in VS Code.
3. Open the integrated terminal.
4. Install dependencies:

   `python -m pip install -r requirements.txt`

5. Run the app:

   `python -m streamlit run app.py`

6. Open the local URL printed in the terminal (usually `http://localhost:8501`).

No API key or separate server is required. The database is created automatically in the project folder.

## Demo flow
1. Open **Report Waste** and submit a sample request.
2. Open **Track Requests** and search for the request ID.
3. Open **Admin Panel** and change its status to In Progress or Completed.
4. Review the dashboard charts and download the CSV.

## Limitations and future improvements
This is a local academic prototype. It does not connect to real municipal collection services or GPS devices. Future versions could add user login, photo uploads, map-based location selection, notifications, route planning, and a live municipal collection integration.
