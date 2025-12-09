Custom PC-Builder App

A desktop application for building custom PC configurations using Python, Tkinter (TTKBootstrap), and SQLite.

Features:

- Select components across all major hardware categories

- Automatic compatibility checking

- Live calculation of total price and estimated power usage

- Parts browser with detailed specifications

- Save, load, and delete PC builds

- Theme settings

Architecture
main.py – application entry point
dashboard.py – main screen for component selection
database.py – SQLite connection and data operations
saved_builds.py – view, load, and delete saved builds
settings_page.py – theme selection and settings
formatters.py – helper formatting functions
pc_builder.db – SQLite hardware database

Database Structure

The app uses a central products table.
Each hardware category (cpu, gpu, motherboard, ram, etc.) has a one-to-one relationship with it.
Saved builds are stored through a many-to-many link table.

Compatibility Logic:

The system validates

- CPU vs motherboard socket

- RAM type vs motherboard support

- PSU wattage requirement

- GPU length vs case space

- C-PU cooler height vs case limit

How to run the program:

1. Installation:

- pip install ttkbootstrap
- python main.py

2. If you do not already have a populated database (pc_builder.db):

- Open database.py
- Uncomment the line inside db_innit():

# load_data(conn)

- Run the program once to generate and populate all tables.
- Comment the line again afterward (to avoid duplicate inserts).
- This will create the database and load all hardware components automatically.

Future Improvements:

- Full parts browser with filters

- Component comparison tool

- Pictures
