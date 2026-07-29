# 🤖 LynxCart AI - Customer Support Chatbot

An AI-powered customer support chatbot built using **Python, Flask, Google Gemini API, and Pandas**. The chatbot assists customers by providing order tracking, product information, refund status, and answers to frequently asked questions using CSV-based data.

---

## 📌 Project Overview

LynxCart AI is designed to simulate a real-world e-commerce customer support assistant. It combines Google's Gemini AI with a Flask web application to provide an interactive chatbot experience.

The chatbot retrieves information from local CSV files and responds to customer queries in a conversational manner.

---

## ✨ Features

- 📦 Track customer orders
- 🛒 Search product information
- 💰 Check refund status
- ❓ Answer frequently asked questions (FAQs)
- 🤖 AI-powered responses using Google Gemini API
- 💬 Interactive chat interface
- 📂 CSV-based data storage
- 🌐 Flask web application

---

## 🛠️ Tech Stack

### Backend
- Python
- Flask

### AI
- Google Gemini API

### Database
- CSV Files
- Pandas

### Frontend
- HTML
- CSS
- JavaScript

### Version Control
- Git
- GitHub

---

## 📁 Project Structure

```
LynxCart-AI
│
├── app.py
├── gemini_ai.py
├── database.py
├── tools.py
├── config.py
├── requirements.txt
├── README.md
│
├── data
│   ├── customers.csv
│   ├── orders.csv
│   ├── products.csv
│   ├── refunds.csv
│   └── faq.csv
│
├── static
│   ├── css
│   └── js
│
└── templates
    ├── index.html
    └── chat.html
```

---

## 🚀 Installation

### Clone the Repository

```bash
git clone https://github.com/YOUR_USERNAME/LynxCart-AI.git
```

### Navigate to the Project

```bash
cd LynxCart-AI
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Create a `.env` File

```env
GEMINI_API_KEY=YOUR_GEMINI_API_KEY
```

### Run the Application

```bash
python app.py
```

Open your browser and visit:

```
http://127.0.0.1:5000
```

---

## 💬 Sample Queries

### Order Tracking

```
Track order ORD1005
```

### Product Search

```
Tell me about Laptop Stand
```

### Refund Status

```
Refund status ORD1002
```

### FAQs

```
How long does delivery take?
```

---

## 📸 Screenshots

Add screenshots of your chatbot here after deployment.

Example:

- Home Page
- Chat Interface
- Order Tracking
- Product Search

---

## 🔮 Future Improvements

- Customer account lookup
- Smart AI tool routing
- Database integration (SQLite/MySQL/PostgreSQL)
- User authentication
- Admin dashboard
- Chat history
- Responsive UI improvements
- Cloud deployment

---

## 👨‍💻 Author

**Suryansh Nigam**

B.Tech (Artificial Intelligence & Machine Learning)

---

## ⭐ Support

If you found this project helpful, consider giving it a ⭐ on GitHub.
