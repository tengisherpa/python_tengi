#abstraction: data hiding : complex events hide from users

#example: ATM , Car bike start process how the engine worl, Login/authentication system

class bike:
    key:False
    clutch=False
    acc=False
    def start(self):
        key=True
        clutch:True
        acc=True
        print("bike start")

b=bike()
b.start()