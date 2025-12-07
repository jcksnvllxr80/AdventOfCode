import time


def get_human_math_answer(homework_matrix: list[list], j: int) -> int:
    current_answer = 0
    for i in range(len(homework_matrix) - 1):
        operator = homework_matrix[-1][j]
        operand = homework_matrix[i][j]
        current_answer = get_result_of_single_operation(current_answer, operand.strip(), operator, i)

    # print(f"Answer for question {j + 1}: {current_answer}")
    return current_answer


def get_result_of_single_operation(current_answer: int, operand_value: str, operator: str, i: int) -> int:
    if operator == "+":
        if i == 0:
            current_answer = int(operand_value)
        else:
            current_answer += int(operand_value)
    elif operator == "*":
        if i == 0:
            current_answer = int(operand_value)
        else:
            current_answer *= int(operand_value)
    elif operator == "-":
        if i == 0:
            current_answer = int(operand_value)
        else:
            current_answer -= int(operand_value)
    elif operator == "/":
        if i == 0:
            current_answer = int(operand_value)
        else:
            current_answer /= int(operand_value)
    return current_answer


def convert_to_cephalopod_operand_list(operand_list: list) -> list:
    length_of_longest_operand = len(max(operand_list, key=len))
    new_operand_list = []

    sanitized_operand_list = operand_list[:]
    for i, operand in enumerate(sanitized_operand_list):
        if len(operand) < length_of_longest_operand:
            sanitized_operand_list[i] = operand.ljust(length_of_longest_operand, ' ')

    for i in range(1, length_of_longest_operand + 1):
        new_operand = ""
        for operand in sanitized_operand_list:
            try:
                new_operand = "".join([new_operand, operand[-i]])
            except IndexError:
                pass

        new_operand_list.append(new_operand)
        new_operand_list = [x.strip() for x in new_operand_list if x.strip()]
    return new_operand_list


def get_cephalopod_math_answer(operand_list: list, operator: str, j: int) -> int:
    current_answer = 0

    cephalopod_operand_list = convert_to_cephalopod_operand_list(operand_list)
    for i in range(len(cephalopod_operand_list)):
        operand = cephalopod_operand_list[i]
        try:
            current_answer = get_result_of_single_operation(current_answer, operand.strip(), operator, i)
        except ValueError:
            print(f"Error: operand '{operand}' is not a number.")

    # print(f"Answer for question {j + 1}: {current_answer}")
    return current_answer


def main():

    ##############################################################################
    ######################### human math homework ################################
    ##############################################################################

    with open("2025/Day6/math-homework.txt") as f:
        homework_lines = f.read().splitlines()

    homework_matrix = []
    for item in homework_lines:
        homework_matrix.append(item.split())

    human_math_homework_sum = 0
    for j in range(len(homework_matrix[0])):
        human_math_homework_sum += get_human_math_answer(homework_matrix, j)

    print(f"Sum of all human answers: {human_math_homework_sum}")

    ##############################################################################
    #################### cephalopod math homework ################################
    ##############################################################################

    with open("2025/Day6/math-homework.txt") as f:
        homework_lines = f.read().splitlines()

    operator_indices = []
    homework_lines_operators = homework_lines[-1][:]
    homework_lines_operators_offset = ' ' + homework_lines_operators
    for i in range(len(homework_lines_operators)):
        if homework_lines_operators_offset[i] == ' ' and homework_lines_operators[i] != ' ':
            operator_indices.append(i)

    # print(f"operator_indices: {operator_indices}")

    cephalopod_math_homework_sum = 0
    for x in range(len(operator_indices)):
        human_math_matrix_n = []
        for y in range(len(homework_lines) - 1):
            try:
                human_math_matrix_n.append(homework_lines[y][operator_indices[x]:operator_indices[x + 1]])
            except IndexError:
                human_math_matrix_n.append(homework_lines[y][operator_indices[x]:])
        cephalopod_math_homework_sum += get_cephalopod_math_answer(human_math_matrix_n, homework_lines_operators[operator_indices[x]], x)

    print(f"Sum of all cephalopod answers: {cephalopod_math_homework_sum}")


if __name__ == "__main__":
    start_time = time.time()

    main()

    end_time = time.time()
    elapsed_time = end_time - start_time
    print(f"Execution time: {elapsed_time:.4f} seconds")