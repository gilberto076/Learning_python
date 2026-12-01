
# expense_service.py
import uuid
from storage import load_expenses, save_all_expenses,save_new_expenses
from storage import load_expenses
from validators import id_exists,validate_required



def prompt_validated(message, validator, *args, ):
    while True:
        raw = input(message) 
        cleaned, error = validator(raw, *args)

        if error:
            print(error)
            continue

        return cleaned

#Create and save an expense / Crear y guardar un gasto
def add_expense(description, amount, category, date):
    expenses = load_expenses()

    expense = {
        "id": str(uuid.uuid4()),
        "description": description,
        "amount": amount,
        "category": category,
        "date": date,
    }
    save_new_expenses(expense)

    return expense

#Return all expenses / Devolver todos los gastos
def get_all_expenses():
    return load_expenses()


def edit_expense(
    expense_id,
    description=None,
    amount=None,
    category=None,
    date=None
):
    expenses = load_expenses()

    # Step 1: Identify the requested changes
    changes = {}

    if description is not None:
        changes["description"] = description

    if amount is not None:
        changes["amount"] = amount

    if category is not None:
        changes["category"] = category

    if date is not None:
        changes["date"] = date

    # Step 2: Prevent unnecessary updates
    if not changes:
        return None

    # Step 3: Find and update the expense
    for expense in expenses:
        if expense.get("id") == expense_id:

            expense.update(changes)

            # Step 4: Persist changes
            save_all_expenses(expenses)

            return expense

    return None


def get_one_expense(expense_id):
    expenses = load_expenses()
    for expense in expenses:
        if expense.get("id") == expense_id:
            return print (expense)
    return None

def prompt_edit_expense():
    """Ask for an expense ID until it matches one, or return None on cancel."""
    while True:
        expense_id = input("Enter ID (or 'q' to cancel): ").strip()

        if expense_id.lower() == "q":
            return None
        
        value, error= validate_required(expense_id,"id")
        if  value is None: 
            print(error)
            continue


        if id_exists(expense_id, load_expenses()) == False :
            print("id doesn't exist try again")
            continue

        get_one_expense(expense_id)

        return expense_id
             

