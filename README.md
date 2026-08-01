# Smart Expense Tracker API

A REST API built using Flask to manage personal expenses.

## Features

- Add Expense
- View Expenses
- Filter Expenses by Category
- Calculate Total Expenses
- Delete Expense

## Installation

```bash
pip install -r requirements.txt
```

## Run Server

```bash
python src/app.py
```

Server runs on:

```
http://127.0.0.1:5000
```

## Run Tests

```bash
python -m pytest tests/
```

## API Endpoints

### Add Expense

POST /expenses

### Get All Expenses

GET /expenses

### Filter By Category

GET /expenses/category/<category>

### Total Expenses

GET /expenses/total

### Category Total

GET /expenses/total/<category>

### Delete Expense

DELETE /expenses/<id>