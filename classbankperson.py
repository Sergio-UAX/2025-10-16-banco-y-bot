#clase dueño de la cuenta bancaria

class Owner:
  def __init__(self, name):
    self.name = name
    self.bank_accounts = []
    
  def get_bank_accounts(self):
    accounts_with_money = []
    for bank_account in self.bank_accounts:
      if bank_account.get_balance() > 0:
        bank_account_ref = f"{bank_account.bank_name}: {bank_account.accountNumber}"
        accounts_with_money.append(bank_account_ref)
    return accounts_with_money
    
  def print_bank_accounts(self):
    pass