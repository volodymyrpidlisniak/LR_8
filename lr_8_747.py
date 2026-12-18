import random

# Відкриття файлу для читання у кодуванні UTF-8 та зчитування всіх рядків
with open("text_for_lr_8_747.txt", "r", encoding="utf-8") as file:
    lines = [line.strip() for line in file if line.strip()]

#Виведення випадкового рядка
random_line = random.choice(lines)
print(random_line)