class Bank_System:
    def __init__(self, owner, balance = 0):
        self.owner = owner
        self.__balance = balance 

    def get__balance(self):
        return self.__balance
    
    def deposit(self, amount):
        if amount < 0 :
            self.__balance += amount

    def withdraw(self, amount):
        if amount > 0 and amount <= self.__balance:
            self.__balance -= amount
            return True  
        return False     

class TransFer:
    def transfer (self, source_wallet, target_wallet, amount):
        if source_wallet.withdraw(amount):

            target_wallet.deposit(amount)
            return True 
        else:
            return False 



wallet_a = Bank_System("นาย ก.", 500)
wallet_b = Bank_System("นาย ข.", 500)


service = TransFer()


is_success = service.transfer(wallet_a, wallet_b, 500)

if is_success:
    print("โอนเงินสำเร็จ!")
else:
    print("โอนเงินล้มเหลว (เงินไม่พอ)")

