class VendingMachine:
    class Item:
        def __init__(self, price: int, stock: int):
            self.__price = price
            self.__stock = stock

        # My code

        @property
        def price(self):
            return self.__price
        
        @price.setter
        def price(self, price):
            self.__price = price

        @property
        def stock(self):
            return self.__stock
        
        @stock.setter
        def stock(self, add):
            self.__stock = add


    def __init__(self, balance: int):
        self.__items = {} 
        self.__balance = balance
        self.__initial_balance = balance
    
    # Continue the class

    def __repr__(self):
        return f"Profit: {self.__balance - self.__initial_balance}"

    def buy(self, name, qty):
        if self.__items[name].stock >= qty:
            self.__items[name].stock -= qty
            self.__balance += self.__items[name].price * qty
        else:
            print("no stock")

    def restock(self, name, price, qty):
        if self.__balance - (price*qty/2) >= 0:
            self.__balance -= price*qty/2
            if not name in self.__items:
                self.__items[name] = self.Item(price, qty)
            else:
                self.__items[name].price = price
                self.__items[name].stock += qty
        else:
            print("you dont have money")

# ----- input output handler -----
line = input().split()
T = int(line[0])
initial_balance = int(line[1])
machine = VendingMachine(initial_balance)
for _ in range(T):
    parts = input().split()
    cmd = parts[0]
    if cmd == "BUY":
        name, qty = parts[1], int(parts[2])
        machine.buy(name, qty)
    elif cmd == "RESTOCK":
        name, price, qty = parts[1], int(parts[2]), int(parts[3])
        machine.restock(name, price, qty)
print(machine)
