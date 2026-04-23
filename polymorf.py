import pandas as pd             #имопрты


class CashSort:       
    def __init__(self, file_path):      #чиатем путь 
        self.df = pd.read_csv(file_path)

    def __pos__(self):
        len1 = len(self.df)     #длина исходная
        self.df.drop_duplicates(inplace=True)       #удаляем дупликаты
        print(f"Удалено дубликатов: {len1 - len(self.df)}")     #выводим количество дубликатов
        return self
    
    def split(self, name):  #разбиваем на два файла
        df_yes = self.df[self.df[name] == 'да']
        df_no = self.df[self.df[name] == 'нет']
        df_yes.to_csv('positive.csv', index=False)  #переводим в файл формата csv
        df_no.to_csv('negative.csv', index=False)


