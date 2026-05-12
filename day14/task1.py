# Bank class create
# bank_acc and back_balance attribute
# method: show detail
# bank_acc, bank_balance must not be directly accessable by object

class bank:
    def __init__(self,bank_acc,bank_balance):
        self.bank_acc=bank_acc
        self.bank_balance=bank_balance
    
    def showdata(self):
        print(f"Bank Acc={self.bank_acc} \n Bank Balance={self.bank_balance}")
    
    def display(self):
        self.showdata()

b=bank(19801115880,150800)
b.display()