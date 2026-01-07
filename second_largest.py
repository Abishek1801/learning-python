def second_largest(numbers):
    if len(numbers) < 2:
        return print("List is too short")
    else:
        first_number = numbers[0]
        second_number = numbers[1]
        for number in numbers:
            if number > first_number:
                second_number = first_number
                first_number = number
            elif number > second_number and number < first_number:
                second_number = number
        return second_number

        


       
       
numbers = [2, 1, 3, 5]
#print(len(list))
print(second_largest(numbers))
