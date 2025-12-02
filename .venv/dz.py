# class Money:
#     money = 0
#     coins = 0
#     def __init__(self,money2,coins2):
#         Money.money = money2;
#         Money.coins = coins2;
#     @classmethod
#     def print_suma(cls):
#         print("money",cls.money,"coins",cls.coins)


# class Product(Money):
#     Name = ""
#     def __init__(self, money2, coins2,name):
#         super().__init__(money2, coins2)
#         Product.Name = name
#     def price_reduction(self,denga,coins):
#         if(Product.money >= denga):
#             Product.money -= denga;
#             if(Product.coins >= coins):
#                 Product.coins -= coins
#             else:
#                 if(Product.money >=1):
#                     Product.money -= 1;
#                     Product.coins += 100;
#                     Product.coins -= coins
#                 else:
#                     print("insufficient funds");
#         else:
#             print("insufficient funds");


# tovar = Product(12,44,"lays")
# tovar.price_reduction(11,66);
# tovar.print_suma();   
            




# class Circle:
#     def __init__(self , r,l):
#         self.r =r;
#         self.l = l;
#     def __eq__(self, other):
#         return self.r == other.r
#     def __add__(self,other):
#         return self.r + other.r;
#     def __sub__(self, other):
#         return self.r - other.r
#     def __iadd__(self, other):
#         if isinstance(other, Circle):
#             self.r += other.r
#         elif isinstance(other, int):
#             self.r += other
#         elif isinstance(other, float):
#             self.r += other
#     def __isub__(self, other):
#         if isinstance(other, Circle):
#             self.r -= other.r
#         elif isinstance(other, int):
#             self.r -= other
#         elif isinstance(other, float):
#             self.r -= other
#         return self
#     def __it__(self,other):
#         return self.l < other.l;
#     def __le__(self,other):
#         return self.l <= other.l;
#     def __gt__(self,other):
#         return self.l > other.l
#     def __ge__(self,other):
#         return self.l >= other.l
        



# class Airplane:
#     def __init__(self , type,people):
#         self.type =type;
#         self.people = people;
#     def __eq__(self, other):
#         return self.r == other.r
    
#     def __eq__(self, other):
#         return self.type == other.type
#     def __add__(self,other):
#         return self.people + other.people;
#     def __sub__(self, other):
#         return self.people - other.people
#     def __iadd__(self, other):
#         if isinstance(other, Airplane):
#             self.people += other.people
#         elif isinstance(other, int):
#             self.people += other
#         elif isinstance(other, float):
#             self.people += other
#     def __isub__(self, other):
#         if isinstance(other, Airplane):
#             self.people -= other.people
#         elif isinstance(other, int):
#             self.people -= other
#         elif isinstance(other, float):
#             self.people -= other
#         return self
#     def __it__(self,other):
#         return self.people < other.people;
#     def __le__(self,other):
#         return self.people <= other.people;
#     def __gt__(self,other):
#         return self.people > other.people
#     def __ge__(self,other):
#         return self.people >= other.people



class Flat:
    def __init__(self , price,area):
        self.area =area;
        self.price = price;
    def __eq__(self, other):
        return self.area == other.area
    def __ne__(self, other):
        return self.area != other.area
    def __it__(self,other):
        return self.price < other.price;
    def __le__(self,other):
        return self.price <= other.price;
    def __gt__(self,other):
        return self.price > other.price
    def __ge__(self,other):
        return self.price >= other.price