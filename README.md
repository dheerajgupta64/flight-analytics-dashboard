# ✈️ Flight Analytics Dashboard

A professional Streamlit-based web application for searching flights and visualizing Indigo Airlines data through interactive charts.

---

## 📊 Project Overview
This project allows users to:
- **Search Flights:** Get real-time flight details based on source and destination.
- **Data Analytics:** Interactive Pie charts for airlines, Bar charts for busy airports, and Line charts for flight frequency.

## 📥 Dataset Download
To use this project, download the dataset from the link below and import it into your MySQL database (Table name should be `flights`):

👉 **[Download Flight Dataset (CSV)](https://drive.google.com/uc?export=download&id=1Vh2HcvUzlil1jxYbJr1n8_UltJfdLOzZ)**

---

## 🛠️ Configuration & Setup

### 1. Database Connection (Important)
To connect the app to your local MySQL server, open **`dbhelper.py`** and update your credentials:

```python
# Change these values in dbhelper.py
self.conn = mysql.connector.connect(
    host='127.0.0.1',       # Your MySQL host
    user='root',            # Your MySQL Username (Change if different)
    password='your_password', # Your MySQL Password (Change this!)
    database='indigo'       # Your Database Name
)
```
### 2. Installation
Run the following commands in your terminal to install dependencies:

Bash

pip install streamlit mysql-connector-python plotly

### 3. Run the Application
Start the dashboard by running:

Bash

streamlit run flightapp.py

### 📂 Project Structure
flightapp.py: The main frontend file (Streamlit UI).

dbhelper.py: The backend logic and SQL database queries.

README.md: Project documentation.
