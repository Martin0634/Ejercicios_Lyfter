class TransactionCategories:
    all_categories = []
    
    def __init__(self, transaction_type, name, background_color):
        self.transaction_type = transaction_type
        self.name = name
        self.background_color = background_color
    
    @staticmethod
    def get_all_categories():
        all_categories_list = []
        for item in TransactionCategories.all_categories:
            all_categories_list.append(item.name)
        return all_categories_list
    
    @staticmethod
    def categories_to_dict():
        data_list = []
        data_dict = {}
        for category in TransactionCategories.all_categories:
            data_dict = {
                'Type': category.transaction_type.title(),
                'Name': category.name.title(),
                'BG Color': category.background_color
            }
            data_list.append(data_dict)
        return data_list
    
    def add_new_category(self):
        flag_found = False
        for category in TransactionCategories.all_categories:
            if category.transaction_type.strip().lower() == self.transaction_type.strip().lower() and category.name.strip().lower() == self.name.strip().lower():
                flag_found = True
        if not flag_found:
            TransactionCategories.all_categories.append(self)

class Transaction:
    all_transactions_data = []
    
    def __init__(self, transaction_date, description, amount, category):
        self.date = transaction_date
        self.description = description
        self.amount = amount
        self.category = category.name
        self.type = category.transaction_type
        self.background_color = category.background_color
    
    def add_valid_transaction(self):
        Transaction.all_transactions_data.append(self)
    
    @staticmethod
    def to_dict(export=None):
        data_list = []
        data_dict = {}
        for transaction in Transaction.all_transactions_data:
            if export:
                data_dict = {
                    'Date': transaction.date,
                    'Description': transaction.description.title(),
                    'Amount': round(float(transaction.amount), 2),
                    'Category': transaction.category.title(),
                    'Type': transaction.type.title(),
                }
            else:
                data_dict = {
                    'Date': transaction.date,
                    'Description': transaction.description.title(),
                    'Amount': round(float(transaction.amount), 2),
                    'Category': transaction.category.title(),
                    'Type': transaction.type.title(),
                    'Background Color': transaction.background_color.strip()
                }
            data_list.append(data_dict)
        return data_list
    
    @staticmethod
    def to_list(export=None):
        data_list = []
        for transaction in Transaction.all_transactions_data:
            if export:
                new_transaction = [
                    transaction.date,
                    transaction.description.title(),
                    round(float(transaction.amount), 2),
                    transaction.category.title(),
                    transaction.type.title(),
                ]
                
            else:
                new_transaction = [
                    transaction.date,
                    transaction.description.title(),
                    round(float(transaction.amount), 2),
                    transaction.category.title(),
                    transaction.type.title(),
                    transaction.background_color.strip()
                ]
            
            data_list.append(new_transaction)
        return data_list
    
    @staticmethod
    def get_total_income():
        total_income = 0
        for transaction in Transaction.all_transactions_data:
            if transaction.type.strip().lower() == 'income':
                total_income += float(transaction.amount)
        return round(total_income, 2)
    
    @staticmethod
    def get_total_expense():
        total_expense = 0
        for transaction in Transaction.all_transactions_data:
            if transaction.type.strip().lower() == 'expense':
                total_expense += float(transaction.amount)
        return round(total_expense, 2)
    
    @staticmethod
    def get_balance():
        return round(Transaction.get_total_income() - Transaction.get_total_expense(), 2)