from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(title="Financial Advisor AI Agent")

class ExpenseInput(BaseModel):
    text: str

@app.get("/")
def home():
    return {"message": "Financial Advisor AI Agent Running"}

@app.post("/expense-agent")
def expense_agent(data: ExpenseInput):
    return {
        "category": "Food"
    }

@app.post("/advisor-agent")
def advisor_agent(data: ExpenseInput):
    return {
        "category": "Food",
        "advice": "Try cooking at home more often."
    }

@app.get("/ocr-agent")
def ocr_agent():
    return {
        "message": "OCR Agent Active"
    }

@app.get("/budget-agent")
def budget_agent():
    return {
        "message": "Budget Agent Active"
    }
expenses = []
@app.post("/expense/add")
def add_expense(data: ExpenseInput):

    expenses.append(data.text)

    return {
        "message": "Expense Added",
        "expense": data.text
    }
@app.get("/expense/list")
def list_expenses():

    return {
        "expenses": expenses
    }