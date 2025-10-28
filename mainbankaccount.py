from classbankaccount import BankAccount
cuenta1 = BankAccount("123456789", 1000)
print (cuenta1.get_balance())

from classbankperson import BankPerson
persona1 = BankPerson("Juan", "Pérez")


from bankbot import Bank_Teller
bot = Bank_Teller("Asistente Bancario")
print(bot.greet_user(persona1.name))
print(bot.provide_balance_info(persona1))
print(bot.farewell_user(persona1.name))
