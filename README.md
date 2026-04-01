# 📊 Habit Tracker (Python + Pixela API)

A Python automation project that **tracks daily coding habits using the Pixela API**.

The program allows you to **create a habit tracking graph, log daily coding hours, update entries, and delete records** using simple HTTP requests.

This project demonstrates **API integration, data visualization through Pixela, and habit tracking automation using Python**.

---

## 🚀 Features

- 📅 Log daily coding hours
- 📊 Visualize coding habits using Pixela graphs
- ✏️ Update previously logged data
- 🗑 Delete incorrect entries
- 🌐 Uses REST API requests
- ⚡ Lightweight Python automation script

---

## 🛠 Technologies Used

- Python 3
- Requests Library
- Pixela API
- Datetime Module

---

## 📂 Project Structure

```bash
habit-tracker/
│
├── habit-tracker/
│   └── tracker.py       # Main habit tracking script
│
└── README.md
```

---

## ⚙️ Requirements

Ensure Python is installed:

```bash
python --version
```

Install required library:

```bash
pip install requests
```

---

## 🚀 How to Run the Project

### Clone the Repository

```bash
git clone https://github.com/adebayoadesugba/habit-tracker.git
```

### Navigate into the Folder

```bash
cd habit-tracker
```

### Run the Script

```bash
python habit-tracker/tracker.py
```

---

## 🔑 Pixela API Setup

Create a Pixela account:

```
https://pixe.la/
```

Replace the placeholders in the code:

```python
TOKEN = "YOUR TOKEN"
USERNAME = "YOUR USERNAME"
```

---

## 📊 Creating a Graph

The script can create a graph to track your coding hours:

```python
graph_parameters = {
    "id": "graph1",
    "name": "Coding Graph",
    "unit": "hours",
    "type": "int",
    "color": "sora"
}
```

This creates a **visual coding habit tracker** similar to GitHub contribution graphs.

---

## 🟩 Adding a Pixel (Log Habit)

Each day you log your coding hours:

```python
post_pixel_parameters = {
    "date": "YYYYMMDD",
    "quantity": "3"
}
```

Example:

```
How many hours did you code today? 4
```

---

## ✏️ Updating a Pixel

If you want to update a recorded entry:

```python
update_pixel_parameters = {
    "quantity": "3"
}
```

---

## 🗑 Deleting a Pixel

To remove an incorrect entry:

```python
DELETE https://pixe.la/v1/users/<username>/graphs/<graphID>/<date>
```

---

## 📈 Example Habit Graph

Your graph can be viewed at:

```
https://pixe.la/v1/users/<username>/graphs/<graphID>.html
```

It will display your **daily coding consistency visually**.

---

## ⚠️ Security Warning

Never expose sensitive data in public repositories.

Do NOT upload:

```
API tokens
User credentials
Private data
```

Instead use:

- Environment variables
- `.env` files
- Secret managers

---

## 🧠 Key Concepts Demonstrated

- REST API integration
- HTTP methods (POST, PUT, DELETE)
- JSON data handling
- Habit tracking automation
- Date formatting with Python
- Data visualization through APIs

---

## 🔮 Future Improvements

- Add graphical user interface (Tkinter or Web UI)
- Track multiple habits
- Add daily reminders
- Store habits locally in a database
- Integrate with calendar apps
- Add weekly statistics dashboard

---

## 👨‍💻 Author

**Adebayo Adesugba**

Full Stack Developer  
Python | JavaScript | React | Node.js | AI Development  

---

## ⭐ Support

If you like this project:

- ⭐ Star the repository
- 🍴 Fork it
- 🧑‍💻 Contribute

---

## 📜 License

This project is open-source and available under the **MIT License**.
