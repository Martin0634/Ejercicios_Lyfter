import FreeSimpleGUI as sg
from actions import validate_input_text_field, save_new_category, sort_categories_by_type, get_today_date, validate_date, validate_input_amount, add_transaction_to_transactions_data, validate_file_name, filter_transactions_by_date, object_to_list, get_row_color
from data import get_transactions_data, save_data_to_csv, export_data_to_new_file, save_category_to_csv, get_categories_data
from const import HEADERS
from class_utilities import Transaction

def main_interface():
    flag_transactions_added = False
    if get_transactions_data() and get_categories_data():
        flag_loaded_data = True
    else:
        flag_loaded_data = False
    transactions_data = Transaction.to_list()
    layout = [
        [sg.Text("PERSONAL FINANCES MANAGER")],
        [sg.Button("Add Category", key='add_category'), sg.Button("Add Income", key='add_income'), sg.Button("Add Expense", key='add_expense'), sg.Button("Export Data", key='export_data'), sg.Button("Exit Manager", key='close')],
        [sg.Table(values=transactions_data, headings=HEADERS, key='transactions_table', enable_events=True, auto_size_columns=True, text_color='#111111', row_colors=get_row_color(transactions_data))],
        [sg.Button("Show All Transactions", key='show_all_transactions')],
        [sg.Frame('Filter By Date', layout=[
        [sg.Text('From Date (yyyy/mm/dd):'), sg.Input(default_text='yyyy/mm/dd', key='filter_from_date', enable_events=True, size=15), sg.Text('To Date (yyyy/mm/dd):'), sg.Input(default_text=get_today_date(), key='filter_to_date', enable_events=True, size=15), sg.Button("Filter", key='filter_data', disabled=True)],
        [sg.Text(key='validation_text', text_color='#ffffff', background_color='#c1121f', visible=False)]
        ])],
        
    ]

    window = sg.Window("Personal Finances Manager", layout)
    
    if flag_loaded_data:
        sg.popup_ok('Data successfully loaded from file.', title='Personal Finance Manger')
    else:
        sg.popup_ok('No file found. No data loaded.', title='Personal Finance Manger')

    while True:
        event, values = window.read()
        
        if event == sg.WIN_CLOSED or event == 'close':
            if flag_transactions_added:
                save_data_to_csv()
                sg.popup_ok('Data saved to file. Finishing Manager', title='Personal Finance Manager')
            else:
                sg.popup_ok('Finishing Manager.', title='Personal Finance Manager')
            window.close()
            break
        
        validate_from_date = validate_date(values['filter_from_date'])
        validate_to_date = validate_date(values['filter_to_date'])
        if validate_from_date == True and validate_to_date == True and values['filter_from_date'] <= values['filter_to_date']:
            window['filter_data'].update(disabled=False)
            window['validation_text'].update("Ready to filter data.", text_color='#ffffff', background_color='#386641', visible=True)
        elif validate_from_date != True:
            window['filter_data'].update(disabled=True)
            window['validation_text'].update('From date: ' + validate_from_date, text_color='#ffffff', background_color='#c1121f', visible=True)
        elif validate_to_date != True:
            window['filter_data'].update(disabled=True)
            window['validation_text'].update('To date: ' + validate_to_date, text_color='#ffffff', background_color='#c1121f', visible=True)
        
        if event == 'transactions_table':
            flag_transactions_added = True
        
        if event == "add_category":
            window['validation_text'].update(visible=False)
            category_interface()
        
        if event == "add_income":
            window['validation_text'].update(visible=False)
            if add_income_interface() == True:
                transactions_data = Transaction.to_list()
                window['transactions_table'].update(values=transactions_data, row_colors=get_row_color(transactions_data))
        
        if event == "add_expense":
            window['validation_text'].update(visible=False)
            if add_expense_interface() == True:
                transactions_data = Transaction.to_list()
                window['transactions_table'].update(values=transactions_data, row_colors=get_row_color(transactions_data))
        
        if event == "export_data":
            window['validation_text'].update(visible=False)
            if not Transaction.all_transactions_data:
                sg.popup_ok("No data to export.")
            else:
                export_data_interface()
        
        if event == 'filter_data':
            if validate_date(values['filter_from_date']) and validate_date(values['filter_to_date']) and values['filter_from_date'] < values['filter_to_date']:
                filtered_transactions = filter_transactions_by_date(values['filter_from_date'], values['filter_to_date'])
                filtered_transactions_list = object_to_list(filtered_transactions)
                window['transactions_table'].update(values=filtered_transactions_list, row_colors=get_row_color(filtered_transactions_list))
        
        if event == 'show_all_transactions':
            window['transactions_table'].update(values=transactions_data, row_colors=get_row_color(transactions_data))
            window['filter_from_date'].update('yyyy/mm/dd')
            window['filter_to_date'].update(get_today_date())
            window['filter_data'].update(disabled=True)
            window['validation_text'].update(visible=False)

def category_interface():
    save_btn = sg.Button(button_text='Save Category', key='save', disabled=True, border_width=2, pad=5)
    
    layout = [
            [sg.Text("PERSONAL FINANCES MANAGER - CATEGORIES")],
            [sg.Frame('Transaction Type', layout=[
            [sg.Radio(text="Income", group_id='transaction_type', key='income_radio', default=True)],
            [sg.Radio(text='Expense', group_id='transaction_type', key='expense_radio')]
            ])],
            [sg.Text(text='Category Name:', key='category_name_label')],
            [sg.Input(key='category_name', focus=True,  enable_events=True, size=25)],
            [sg.Input(key='category_color', visible=False, enable_events=True), sg.ColorChooserButton("Choose Category Color: ", key='category_color_btn', target='category_color')],
            [sg.Text(key='validation_text', text_color='#ffffff', background_color='#c1121f', visible=False)],
            [save_btn, sg.Button("Back to Manager", key='back')]
        ]
    
    window = sg.Window("Personal Finances Manager - Add a Category", layout)
    
    while True:
        event, values = window.read()
        
        if event == sg.WIN_CLOSED or event == 'back':
            window.close()
            break
        
        input_field = validate_input_text_field(values['category_name'])
        if input_field == True and values['category_color'] != '':
            window['validation_text'].update("Ready to Save Category.", text_color='#ffffff', background_color='#386641', visible=True)
            save_btn.update(disabled=False)
        elif input_field != True:
            window['validation_text'].update('Category name: ' + input_field, text_color='#ffffff', background_color='#c1121f', visible=True)
            save_btn.update(disabled=True)
        elif values['category_color'] == '':
            window['validation_text'].update('Select a category color', text_color='#ffffff', background_color='#c1121f', visible=True)
            save_btn.update(disabled=True)
        
        if event == 'save':
            if values['income_radio']:
                save_new_category_interface('Income', values['category_name'], values['category_color'])
            elif values['expense_radio']:
                save_new_category_interface('Expense', values['category_name'], values['category_color'])
            save_btn.update(disabled=True)
            window.close()

def save_new_category_interface(transaction_type, category_name, category_color):
    layout = [
        [sg.Text("PERSONAL FINANCES MANAGER - CONFIRM NEW CATEGORY")],
        [sg.Text(text=f'Transaction Type: {transaction_type}')],
        [sg.Text(text=f'Category Name: {category_name}')],
        [sg.Text(text='Category Color:'), sg.Canvas(key='cat_color', background_color=category_color, size=(25,15))],
        [sg.Button('Confirm', key='confirm_new_category', focus=True), sg.Button('Cancel', key='cancel')]
    ]
    
    window = sg.Window('Personal Finances Manager - Confirm Category', layout)
    
    while True:
        event, values = window.read()
        if event == sg.WIN_CLOSED or event == 'cancel':
            window.close()
            break
        if event == 'confirm_new_category':
            if save_new_category(transaction_type, category_name, category_color):
                save_category_to_csv()
                sg.popup('Category saved.', title='Personal Finance Manager - Saved Category')
                window.close()
                break
            else:
                sg.popup_ok('Category already exists.', title='Personal Finance Manager')
                window.close()
                break

def add_income_interface():
    all_income_categories = sort_categories_by_type('income')
    income_categories = []
    for category in all_income_categories:
        income_categories.append(category.name.title())
        
    save_income_btn = sg.Button('Save Income', key='save_income', disabled=True, enable_events=True)
    
    layout = [
        [sg.Text("PERSONAL FINANCES MANAGER - NEW INCOME")],
        [sg.Text('Income Date (yyyy/mm/dd):'), sg.Input(default_text=get_today_date(), key='transaction_date', enable_events=True, size=15)],
        [sg.Text('Category:'), sg.Combo(income_categories, default_value='Select a category', key='income_category', enable_events=True, auto_size_text=True)],
        [sg.Text('Income Amount: $'), sg.Input(key='transaction_amount', enable_events=True, size=15)],
        [sg.Text('Income Description:'), sg.Input(key='transaction_description', enable_events=True, size=25)],
        [sg.Text(key='validation_text', text_color='#ffffff', background_color='#c1121f', visible=False)],
        [save_income_btn, sg.Button('Back to Manager', key='back')],
    ]
    
    window = sg.Window('Personal Finances Manager', layout)
    if len(income_categories) == 0:
        sg.popup_error("No categories added. Can't add a transaction.", title='Personal Finance Manager')
        window.close()
    
    while True:
        event, values = window.read()
        
        if event == sg.WIN_CLOSED or event == 'back':
            window.close()
            return False

        validation_date = validate_date(values['transaction_date'])
        validation_amount = validate_input_amount(values['transaction_amount'])
        validation_description = validate_input_text_field(values['transaction_description'])
        if validation_date == True and values['income_category'] != 'Select a category' and validation_amount == True and validation_description == True:
            save_income_btn.update(disabled=False)
            window['validation_text'].update("Ready to Save Transaction.", text_color='#ffffff', background_color='#386641', visible=True)
        else:
            message = ''
            if validation_date != True:
                message = validation_date
                window['validation_text'].update(message, text_color='#ffffff', background_color='#c1121f', visible=True)
                save_income_btn.update(disabled=True)
            elif values['income_category'] == 'Select a category':
                message = 'Select a Category'
                window['validation_text'].update(message, text_color='#ffffff', background_color='#c1121f', visible=True)
                save_income_btn.update(disabled=True)
            elif validation_amount != True:
                message = validation_amount
                window['validation_text'].update(message, text_color='#ffffff', background_color='#c1121f', visible=True)
                save_income_btn.update(disabled=True)
            elif validation_description != True:
                message = validation_description
                window['validation_text'].update('Description: ' + message, text_color='#ffffff', background_color='#c1121f', visible=True)
                save_income_btn.update(disabled=True)
        
        if event == 'save_income':
            category_color = ''
            for category in all_income_categories:
                if category.name.strip().lower() == values['income_category'].strip().lower():
                    category_color = category.background_color
            income_transaction = [
                values['transaction_date'],
                values['transaction_description'],
                values['transaction_amount'],
                values['income_category'],
                'income',
                category_color
            ]
            add_transaction_to_transactions_data(income_transaction)
            save_data_to_csv()
            sg.popup('Transaction saved.', title='Personal Finance Manager - Saved Income')
            window.close()
            return True

def add_expense_interface():
    all_expense_categories = sort_categories_by_type('expense')
    expense_categories = []
    for category in all_expense_categories:
        expense_categories.append(category.name.title())

    save_expense_btn = sg.Button('Save Expense', key='save_expense', disabled=True, enable_events=True)
    
    layout = [
        [sg.Text("PERSONAL FINANCES MANAGER - NEW EXPENSE")],
        [sg.Text('Expense Date (yyyy/mm/dd):'), sg.Input(default_text=get_today_date(), key='transaction_date', enable_events=True, size=15)],
        [sg.Text('Category:'), sg.Combo(expense_categories, default_value='Select a category', key='expense_category', enable_events=True, auto_size_text=True)],
        [sg.Text('Expense Amount: $'), sg.Input(key='transaction_amount', enable_events=True, size=15)],
        [sg.Text('Expense Description:'), sg.Input(key='transaction_description', enable_events=True, size=25)],
        [sg.Text(key='validation_text', text_color='#ffffff', background_color='#c1121f', visible=False)],
        [save_expense_btn, sg.Button('Back to Manager', key='back')],
    ]
    
    window = sg.Window('Personal Finances Manager', layout)
    if len(expense_categories) == 0:
        sg.popup_error("No categories added. Can't add a transaction.", title='Personal Finance Manager')
        window.close()
    
    while True:
        event, values = window.read()
        
        if event == sg.WIN_CLOSED or event == 'back':
            window.close()
            return False

        validation_date = validate_date(values['transaction_date'])
        validation_amount = validate_input_amount(values['transaction_amount'])
        validation_description = validate_input_text_field(values['transaction_description'])
        if validation_date == True and values['expense_category'] != 'Select a category' and validation_amount == True and validation_description == True:
            save_expense_btn.update(disabled=False)
            window['validation_text'].update("Ready to Save Transaction.", text_color='#ffffff', background_color='#386641', visible=True)
        else:
            message = ''
            if validation_date != True:
                message = validation_date
                window['validation_text'].update(message, text_color='#ffffff', background_color='#c1121f', visible=True)
                save_expense_btn.update(disabled=True)
            elif values['expense_category'] == 'Select a category':
                message = 'Select a Category'
                window['validation_text'].update(message, text_color='#ffffff', background_color='#c1121f', visible=True)
                save_expense_btn.update(disabled=True)
            elif validation_amount != True:
                message = validation_amount
                window['validation_text'].update(message, text_color='#ffffff', background_color='#c1121f', visible=True)
                save_expense_btn.update(disabled=True)
            elif validation_description != True:
                message = validation_description
                window['validation_text'].update('Description: ' + message, text_color='#ffffff', background_color='#c1121f', visible=True)
                save_expense_btn.update(disabled=True)
        
        if event == 'save_expense':
            category_color = ''
            for category in all_expense_categories:
                if category.name.strip().lower() == values['expense_category'].strip().lower():
                    category_color = category.background_color
            expense_transaction = [
                values['transaction_date'],
                values['transaction_description'],
                values['transaction_amount'],
                values['expense_category'],
                'expense',
                category_color
            ]
            add_transaction_to_transactions_data(expense_transaction)
            save_data_to_csv()
            sg.popup('Transaction saved.', title='Personal Finance Manager - Saved Expense')
            window.close()
            return True

def export_data_interface():
    layout = [
        [sg.Button('Back to Manager', key='back')],
        [sg.FolderBrowse('Select Folder', initial_folder='C:\\', key='new_file_path', enable_events=True)],
        [sg.Text('New FIle Location: ', auto_size_text=True), sg.Text(key='show_new_file_path')],
        [sg.Text('File Name:'), sg.Input(key='new_file_name', enable_events=True, size=15)],
        [sg.Text(key='validation_text', text_color='#ffffff', background_color='#c1121f', visible=False)],
        [sg.Button('Save File', key='save_file_btn', disabled=True, enable_events=True)]
    ]
    
    window = sg.Window('Personal Finance Manager - Export to File', layout)
    
    while True:
        event, values = window.read()
        window['show_new_file_path'].update(values['new_file_path'])
        if event == sg.WIN_CLOSED or event == 'back':
            window.close()
            break
        
        if validate_file_name(values['new_file_name']) and values['new_file_path']:
            window['save_file_btn'].update(disabled=False)
            window['validation_text'].update('Valid File Name.', text_color='#ffffff', background_color='#386641', visible=True)
        else:
            if not validate_file_name(values['new_file_name']) and not values['new_file_path']:
                window['save_file_btn'].update(disabled=True)
                window['validation_text'].update('Invalid file name. Select location folder.', text_color='#ffffff', background_color='#c1121f', visible=True)
            elif not validate_file_name(values['new_file_name']) and values['new_file_path']:
                window['save_file_btn'].update(disabled=True)
                window['validation_text'].update('Invalid file name.', text_color='#ffffff', background_color='#c1121f', visible=True)
            elif validate_file_name(values['new_file_name']) and not values['new_file_path']:
                window['save_file_btn'].update(disabled=True)
                window['validation_text'].update('Select location folder.', text_color='#ffffff', background_color='#c1121f', visible=True)
                
        if event == 'new_file_path':
            window['show_new_file_path'].update(values['new_file_path'])
        
        if event == 'save_file_btn':
            file_path = f"{values['new_file_path']}/{values['new_file_name']}"
            if export_data_to_new_file(file_path):
                sg.popup_ok('File Saved', title='Personal Finance Manager')
                window.close()
                break
            else:
                sg.popup_ok('Permission denied. File not Saved', title='Personal Finance Manager')
                window.close()
                break