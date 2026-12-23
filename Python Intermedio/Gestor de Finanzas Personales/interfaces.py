import FreeSimpleGUI as sg
from actions import validate_input_text_field, save_new_category, get_today_date, validate_date, validate_input_amount, add_transaction_to_transactions_data, validate_file_name, filter_transactions_by_date, object_to_list, get_row_color, validate_category, validate_file_folder
from data import get_transactions_data, save_data_to_csv, export_data_to_new_file, save_category_to_csv, get_categories_data
from const import HEADERS
from class_utilities import Transaction, TransactionCategory
from pathlib import Path

def main_interface():
    
    get_transactions = get_transactions_data()
    get_categories = get_categories_data()
    if get_transactions and get_categories:
        flag_loaded_data = 'Data successfully loaded from file.'
    elif get_transactions:
        flag_loaded_data = 'Data successfully loaded from file.'
    elif get_categories:
        flag_loaded_data = 'Categories data loaded. Add a transaction.'
    else:
        flag_loaded_data = 'No data loaded. Add a category'
    
    transactions_data = Transaction.switching_data_output('list')
    
    layout = [
        [sg.Text("PERSONAL FINANCES MANAGER")],
        [sg.Button("Add Category", key='add_category'), sg.Button("Add Income", key='add_income'), sg.Button("Add Expense", key='add_expense'), sg.Button("Export Data", key='export_data'), sg.Button("Exit Manager", key='close')],
        [sg.Table(values=transactions_data, headings=HEADERS, key='transactions_table', enable_events=True, auto_size_columns=True, text_color='#111111', row_colors=get_row_color(transactions_data))],
        [sg.Button("Show All Transactions", key='show_all_transactions')],
        [sg.Frame('Filter By Date', layout=[
        [sg.Text('From Date (yyyy-mm-dd):'), sg.Input(default_text='yyyy-mm-dd', key='filter_from_date', enable_events=True, size=15), sg.Text('To Date (yyyy-mm-dd):'), sg.Input(default_text=get_today_date(), key='filter_to_date', enable_events=True, size=15), sg.Button("Filter", key='filter_data', disabled=True)],
        [sg.Text(key='validation_text', text_color='#ffffff', background_color='#c1121f', visible=False)]
        ])],
        
    ]

    window = sg.Window("Personal Finances Manager", layout)
    sg.popup_ok(flag_loaded_data, title='Personal Finance Manger')

    while True:
        event, values = window.read()
        
        if event == sg.WIN_CLOSED or event == 'close':
            save_data_to_csv()
            sg.popup_ok('Finishing Manager.', title='Personal Finance Manager')
            window.close()
            return
        
        validate_from_date = validate_date(values['filter_from_date'])
        validate_to_date = validate_date(values['filter_to_date'])
        if not validate_from_date[0]:
            window['filter_data'].update(disabled=True)
            window['validation_text'].update('From date: ' + validate_from_date[1], text_color='#ffffff', background_color='#c1121f', visible=True)
        
        elif not validate_to_date[0]:
            window['filter_data'].update(disabled=True)
            window['validation_text'].update('To date: ' + validate_to_date[1], text_color='#ffffff', background_color='#c1121f', visible=True)
        
        elif values['filter_from_date'] > values['filter_to_date']:
            window['filter_data'].update(disabled=True)
            window['validation_text'].update('From date can not be later than To date.', text_color='#ffffff', background_color='#c1121f', visible=True)
        
        else:
            window['filter_data'].update(disabled=False)
            window['validation_text'].update("Ready to filter data.", text_color='#ffffff', background_color='#386641', visible=True)
        
        if event == "add_category":
            window['validation_text'].update(visible=False)
            category_interface()
        
        if event == "add_income":
            window['validation_text'].update(visible=False)
            if add_transaction_interface('income'):
                transactions_data = Transaction.switching_data_output('list')
                window['transactions_table'].update(values=transactions_data, row_colors=get_row_color(transactions_data))
        
        if event == "add_expense":
            window['validation_text'].update(visible=False)
            if add_transaction_interface('expense'):
                transactions_data = Transaction.switching_data_output('list')
                window['transactions_table'].update(values=transactions_data, row_colors=get_row_color(transactions_data))
        
        if event == "export_data":
            window['validation_text'].update(visible=False)
            if not Transaction.all_transactions_data:
                sg.popup_ok("No data to export.")
            else:
                export_data_interface()
        
        if event == 'filter_data':
            filtered_transactions = filter_transactions_by_date(values['filter_from_date'], values['filter_to_date'])
            filtered_transactions_list = object_to_list(filtered_transactions)
            window['transactions_table'].update(values=filtered_transactions_list, row_colors=get_row_color(filtered_transactions_list))
        
        if event == 'show_all_transactions':
            window['transactions_table'].update(values=transactions_data, row_colors=get_row_color(transactions_data))
            window['filter_from_date'].update('yyyy-mm-dd')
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
        if not input_field[0]:
            window['validation_text'].update('Category name: ' + input_field[1], text_color='#ffffff', background_color='#c1121f', visible=True)
            save_btn.update(disabled=True)
            
        elif values['category_color'] == '':
            window['validation_text'].update('Select a category color', text_color='#ffffff', background_color='#c1121f', visible=True)
            save_btn.update(disabled=True)
            
        else:
            window['validation_text'].update("Ready to Save Category.", text_color='#ffffff', background_color='#386641', visible=True)
            save_btn.update(disabled=False)
        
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
                category_saved = save_category_to_csv()
                if category_saved[0]:
                    sg.popup_ok(category_saved[1], title='Personal Finance Manager - Saved Category')
                    window.close()
                    break
                else:
                    sg.popup_error(category_saved[1], title='Personal Finance Manager - Not Saved Category')
                    TransactionCategory.all_categories.pop()
                    window.close()
                    break
            else:
                sg.popup_ok('Category already exists.', title='Personal Finance Manager')
                window.close()
                return

def add_transaction_interface(transaction_type):
    transaction_categories = TransactionCategory.sort_categories_by_type(transaction_type.lower())
    categories = []
    for category in transaction_categories:
        categories.append(category.name.title())
        
    if len(categories) == 0:
        sg.popup_error("No categories added. Can't add a transaction.", title='Personal Finance Manager')
        return
    
    save_btn = sg.Button('Save ' + transaction_type.title(), key='save_transaction', disabled=True, enable_events=True)
    
    layout = [
        [sg.Text("PERSONAL FINANCES MANAGER - NEW TRANSACTION")],
        [sg.Text(transaction_type.title() + ' Date (yyyy-mm-dd):'), sg.Input(default_text=get_today_date(), key='transaction_date', enable_events=True, size=15)],
        [sg.Text('Category:'), sg.Combo(categories, default_value='Select a category', key='transaction_category', enable_events=True, auto_size_text=True)],
        [sg.Text(transaction_type.title() + ' Amount: $'), sg.Input(key='transaction_amount', enable_events=True, size=15)],
        [sg.Text(transaction_type.title() + ' Description:'), sg.Input(key='transaction_description', enable_events=True, size=25)],
        [sg.Text(key='validation_text', text_color='#ffffff', background_color='#c1121f', visible=False)],
        [save_btn, sg.Button('Back to Manager', key='back')],
    ]
    
    window = sg.Window('Personal Finances Manager', layout)
    
    while True:
        event, values = window.read()
        
        if event == sg.WIN_CLOSED or event == 'back':
            window.close()
            return
        
        validation_form = [
            validate_date(values['transaction_date']),
            validate_input_amount(values['transaction_amount']),
            validate_input_text_field(values['transaction_description']),
            validate_category(values['transaction_category'])
        ]
        
        for is_valid, message in validation_form:
            if not is_valid:
                window['validation_text'].update(message, text_color='#ffffff', background_color='#c1121f', visible=True)
                save_btn.update(disabled=True)
                break
        
        else:
            window['validation_text'].update("Ready to Save Transaction.", text_color='#ffffff', background_color='#386641', visible=True)
            save_btn.update(disabled=False)
        
        if event == 'save_transaction':
            category_color = ''
            for category in transaction_categories:
                if category.name.strip().lower() == values['transaction_category'].strip().lower():
                    category_color = category.background_color
            transaction = [
                values['transaction_date'],
                values['transaction_description'],
                values['transaction_amount'],
                values['transaction_category'],
                transaction_type,
                category_color
            ]
            add_transaction_to_transactions_data(transaction)
            result_save = save_data_to_csv()
            sg.popup(result_save[1], title='Personal Finance Manager - Save Transaction')
            if not result_save[0]:
                Transaction.all_transactions_data.pop()
                window.close()
                return False
            else:
                window.close()
                return True

def export_data_interface():
    layout = [
        [sg.Button('Back to Manager', key='back')],
        [sg.FolderBrowse('Select Folder', initial_folder='C:\\', key='new_file_path', enable_events=True)],
        [sg.Text('New FIle Location: ', auto_size_text=True), sg.Text(key='show_new_file_path')],
        [sg.Text('File Name:'), sg.Input(key='new_file_name', enable_events=True, size=15),sg.Text('.csv')],
        [sg.Text(key='validation_text', text_color='#ffffff', background_color='#c1121f', visible=False)],
        [sg.Button('Save File', key='save_file_btn', disabled=True, enable_events=True)]
    ]
    
    window = sg.Window('Personal Finance Manager - Export to CSV File', layout)
    
    while True:
        event, values = window.read()
        window['show_new_file_path'].update(values['new_file_path'])
        if event == sg.WIN_CLOSED or event == 'back':
            window.close()
            break
        
        print(values['new_file_path'])
        form_validations = [
            validate_file_name(values['new_file_name']),
            validate_file_folder(values['new_file_path'])
        ]
        
        for is_valid, message in form_validations:
            if not is_valid:
                window['save_file_btn'].update(disabled=True)
                window['validation_text'].update(message, text_color='#ffffff', background_color='#c1121f', visible=True)
                break
        else:
            window['save_file_btn'].update(disabled=False)
            window['validation_text'].update('Valid File Name.', text_color='#ffffff', background_color='#386641', visible=True)

        if event == 'new_file_path':
            window['show_new_file_path'].update(values['new_file_path'])
        
        if event == 'save_file_btn':
            folder_path = Path(values['new_file_path'])
            file_name = f"{values['new_file_name']}.csv"
            file_path = folder_path / file_name
            export_result = export_data_to_new_file(file_path)
            if not export_result[0]:
                sg.popup_ok(export_result[1], title='Personal Finance Manager')
                window.close()
                return
            else:
                sg.popup_ok(export_result[1], title='Personal Finance Manager')
                window.close()
                break