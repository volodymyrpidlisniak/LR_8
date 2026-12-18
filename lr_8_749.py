from datetime import date

# Зчитування компонентів першої дати (рік, місяць, день)
year1 = int(input())
month1 = int(input())
day1 = int(input())

# Зчитування компонентів другої дати (рік, місяць, день)
year2 = int(input())
month2 = int(input())
day2 = int(input())

# Формування об'єктів дат та обчислення кількості днів між ними
date1 = date(year1, month1, day1)
date2 = date(year2, month2, day2)
days_between = abs((date2 - date1).days)

print(days_between)