Для удобства проверки ДЗ добавлю его в файл readme

Задание 1
Вывести на экран циклом пять строк из нулей, причем каждая строка должна быть пронумерована;

Решение:

```
for i in range(5):
    i = i + 1
    print(f'{i} строка = 0')
```

Задание 2
Составьте программу, выводящую на экран квадраты чисел от 10 до 20;

Решение:

```
for i in range(10, 21):
    print(i**2)
```

Задание 3
Составьте программу, которая вычисляет сумму чисел от 1 до n(включительно). Значение n вводится с клавиатуры;

Решение:

```
user_input_number = int(input("Введите число n: "))
result = 0
for i in range(1, user_input_number + 1):
    result += i
print(result)
```
Задание 4
Используя цикл while запрашивай у пользователя число пока он не введёт его больше 0, но меньше 10.
После того, как пользователь введет корректное число, увеличь его в 5 раз и выведи на экран. 

Решение:

```
user_input_number = int(input("Введите число: "))

while user_input_number < 0 or user_input_number > 10:
    user_input_number = int(input("Введите число еще раз: "))
    if user_input_number > 0 and user_input_number < 10:
        break
print(f'{user_input_number} * {user_input_number} = {user_input_number * user_input_number}')
```
