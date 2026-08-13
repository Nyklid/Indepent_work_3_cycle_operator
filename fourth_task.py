user_input_number = int(input("Введите число: "))

while user_input_number < 0 or user_input_number > 10:
    user_input_number = int(input("Введите число еще раз: "))
    if user_input_number > 0 and user_input_number < 10:
        break
print(f'{user_input_number} * {user_input_number} = {user_input_number * user_input_number}')