

from expense_service import add_expense, prompt_validated, edit_expense,prompt_edit_expense
from validators import (
    validate_required,
    validate_amount,
    validate_date,
    validate_category,
    validate_menu_enter
)

categories = ["Food", "Transportation", "Housing", "Health", "Education", "Entertainment","Services", "Other"]

# showing the menu to the user 
def show_menu():
    ...
    print("...Expense manager choise an opcion...")
    print("...1.add new expensive...")
    print("...2.edit an expensive...")
    print("...3.delete an expense")
    print("...4.list expensive...")
    print("...press Enter to quit")

# validating data enter 
    options = [1,2,3,4]
    choise = validate_menu_enter(options)
    return choise
   


#printing the menu and getting the user choise
def get_user_choice():
    choise = show_menu()
    print(f"User choice: {choise}")
    return choise
    



def handle_add_expense():
     
   # menu.py
    description = prompt_validated(
                  "Enter description: ",
                   validate_required,
                     "Description")

    amount      = prompt_validated(
                 "Enter amount: ",
                  validate_amount)
    
    show_categories()

    category    = prompt_validated(
                  "Enter category: ",
                   validate_category, 
                   categories)

    date        = prompt_validated(
                  "Enter date (DD/MM/YYYY): ",
                   validate_date)

    expense = add_expense(description, amount, category, date)
    
    print(f"Saved. New id: {expense['id']}")

    


def show_categories():
    categories1 = categories
    print("Available categories:")
    for category in categories1:
        print(category)



def handle_edit_expense():
    print("Editing an expense...")

    # Step 1: Find the expense
    expense_id = prompt_edit_expense()

    # Step 2: Initialize optional changes
    description = None
    amount = None
    category = None
    date = None

    # Step 3: Ask which fields should change
    if input("Change description? (y/n): ").strip().lower() == "y":
        description = prompt_validated(
            "Enter new description: ",
            validate_required,
            "Description"
        )

    if input("Change amount? (y/n): ").strip().lower() == "y":
        amount = prompt_validated(
            "Enter new amount: ",
            validate_amount
        )

    if input("Change category? (y/n): ").strip().lower() == "y":
        show_categories()
        category = prompt_validated(
            "Enter category: ",
            validate_category,
            categories
        )

    if input("Change date? (y/n): ").strip().lower() == "y":
        date = prompt_validated(
            "Enter date (DD/MM/YYYY): ",
            validate_date
        )

    # Step 4: Execute the update
    updated_expense = edit_expense(
        expense_id=expense_id,
        description=description,
        amount=amount,
        category=category,
        date=date
    )

    if updated_expense:
        print("Expense updated successfully!")
    else:
        print("Could" \
        " not update the expense.")






def handle_delete_expense():
    print("Deleting an expense...")


def handle_list_expensive():
    print("Listing expenses...")

def run_menu():
    while True:
        choice = get_user_choice()

        if choice == 1:
            handle_add_expense()
        elif choice == 2:
            ...
          #  handle_edit_expense()
        elif choice == 3:
            handle_delete_expense()
        elif choice == 4:
            handle_list_expensive()
        else:
            print("Exiting...")
            break
    
    