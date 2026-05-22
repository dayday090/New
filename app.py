import streamlit as st
import pandas as pd
import sqlite3
from datetime import datetime
import os
import plotly.express as px

st.set_page_config(
    page_title="Cost Tracker",
    layout="centered",      
    initial_sidebar_state="collapsed"
)

st.title("🏗️ Cost Tracker")

# Create receipts folder
if not os.path.exists("receipts"):
    os.makedirs("receipts")

# ====================== DATABASE SETUP ======================
def init_db():
    conn = sqlite3.connect('company_costs.db')
    c = conn.cursor()
    
    c.execute('''CREATE TABLE IF NOT EXISTS jobs (job_name TEXT PRIMARY KEY)''')
    
    default_jobs = ["Office Renovation", "Kitchen Remodel", "Bathroom Addition", "Deck Build", "General Maintenance"]
    for job in default_jobs:
        c.execute("INSERT OR IGNORE INTO jobs (job_name) VALUES (?)", (job,))
    
    c.execute('''CREATE TABLE IF NOT EXISTS expenses (
                    id INTEGER PRIMARY KEY, date TEXT, job_name TEXT, category TEXT,
                    description TEXT, amount REAL, receipt_path TEXT, entered_by TEXT)''')
    
    c.execute('''CREATE TABLE IF NOT EXISTS time_entries (
                    id INTEGER PRIMARY KEY, date TEXT, employee TEXT, job_name TEXT,
                    task TEXT, hours REAL, rate REAL, entered_by TEXT)''')
    conn.commit()
    conn.close()

init_db()

def get_jobs():
    conn = sqlite3.connect('company_costs.db')
    jobs = pd.read_sql_query("SELECT job_name FROM jobs", conn)['job_name'].tolist()
    conn.close()
    return jobs

def add_job(job_name):
    conn = sqlite3.connect('company_costs.db')
    c = conn.cursor()
    c.execute("INSERT OR IGNORE INTO jobs (job_name) VALUES (?)", (job_name,))
    conn.commit()
    conn.close()

def add_expense(date, job, cat, desc, amt, receipt_path, entered_by):
    conn = sqlite3.connect('company_costs.db')
    c = conn.cursor()
    c.execute("INSERT INTO expenses VALUES (NULL,?,?,?,?,?,?,?)", 
              (date, job, cat, desc, amt, receipt_path, entered_by))
    conn.commit()
    conn.close()

def add_time_entry(date, emp, job, task, hours, rate, entered_by):
    conn = sqlite3.connect('company_costs.db')
    c = conn.cursor()
    c.execute("INSERT INTO time_entries VALUES (NULL,?,?,?,?,?,?,?)", 
              (date, emp, job, task, hours, rate, entered_by))
    conn.commit()
    conn.close()

def get_expenses():
    conn = sqlite3.connect('company_costs.db')
    df = pd.read_sql_query("SELECT * FROM expenses ORDER BY date DESC", conn)
    conn.close()
