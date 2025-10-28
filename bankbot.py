#generate a bank chatbot
class Bank_Teller:
    def __init__(self, name):
        self.name = name

    def greet_user(self, user_name):
        return f"Hola {user_name}, bienvenido al banco. ¿En qué puedo ayudarte hoy?"

    def provide_balance_info(self, owner):
        accounts = owner.get_bank_accounts()
        if not accounts:
            return "No tienes cuentas con saldo positivo."
        info = "Tus cuentas con saldo positivo son:\n"
        for account in accounts:
            info += f"- {account}\n"
        return info

    def farewell_user(self, user_name):
        return f"Gracias por usar nuestros servicios, {user_name}. ¡Hasta luego!"