from polymorf import CashSort


choice = int(input("Выберите номер задания(у нас : 1) \n"))
match choice:
    case 1:
        obj = CashSort('var9.csv')    
        obj = +obj
        obj.split('Cash-back')