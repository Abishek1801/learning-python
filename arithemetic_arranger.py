def arithemetic_arranger(problems, show_result=False):
    # Check if the number of problems exceeds 5
    if len(problems) > 5:
        return "Error: Too many problems."

    # Initialize lists to store the components of the problems
    first_numbers = []
    operators = []
    second_numbers = []
    results = []

    # Process each problem
    for problem in problems:
        parts = problem.split()
        first_number = parts[0]
        operator = parts[1]
        second_number = parts[2]

        # Validate the operator
        if operator not in ['+', '-']:
            return "Error: Operator must be '+' or '-'."

        # Validate the numbers
        if not (first_number.isdigit() and second_number.isdigit()):
            return "Error: Numbers must only contain digits."

        if len(first_number) > 4 or len(second_number) > 4:
            return "Error: Numbers cannot be more than four digits."

        # Store the components
        first_numbers.append(first_number)
        operators.append(operator)
        second_numbers.append(second_number)

        # Calculate result if required
        if show_result:
            if operator == '+':
                results.append(str(int(first_number) + int(second_number)))
            else:
                results.append(str(int(first_number) - int(second_number)))

    # Format the output
    arranged_problems = []
    for i in range(len(problems)):
        width = max(len(first_numbers[i]), len(second_numbers[i])) + 2
        first_line = first_numbers[i].rjust(width)
        second_line = operators[i] + ' ' + second_numbers[i].rjust(width - 2)
        line = '-' * width

        arranged_problems.append(first_line)
        arranged_problems.append(second_line)
        arranged_problems.append(line)

    # Add results if required
    if show_result:
        for i in range(len(results)):
            arranged_problems.append(results[i].rjust(len(arranged_problems[i]) - 1))

    return '\n'.join(arranged_problems) 

# STILL TO DO