import re
import random
import deadcodeInjection
# 랜덤한 숫자를 출력하는 코드 블록을 추가하는 함수
def add_fake_branches(control_block, num_fake_branches, indent_level):
    modified_control_block = control_block
    for _ in range(num_fake_branches):
        operators = ['==', '!=', '>', '<', '>=', '<=', '&&', '||']
        operator1, operator2 = random.choice(operators), random.choice(operators)
        num1, num2, num3 = random.randint(1, 10), random.randint(1, 10), random.randint(1, 10)

        random_condition = f'({num1} {operator1} {num2}) {operator2} {num3}'
        random_number = random.randint(1, 100)  # 랜덤한 숫자 생성

        random_code = deadcodeInjection.generate_random_javascript(random.randint(1, 2))

        modified_control_block += f'\n{" " * indent_level}if ({random_condition}) {{'
        modified_control_block += f'\n{" " * (indent_level + 2)}{random_code}'
        modified_control_block += f'\n{" " * indent_level}}} else {{'
        modified_control_block += f'\n{" " * (indent_level + 2)}{random_code}'
        modified_control_block += f'\n{" " * indent_level}}}'

    return modified_control_block

# 제어문을 난독화하는 함수
def controlFlow(javascript_code, num_fake_branches=1):
    control_statement_pattern = r'(if|else if|else|while|for|do|switch)\s*\(([^()]+)\)\s*(\{[^{}]*\})?'

    matches = list(re.finditer(control_statement_pattern, javascript_code))

    modified_code = javascript_code

    for match in reversed(matches):  # 인덱스를 수정하지 않기 위해 역순으로 처리
        control_statement = match.group(1)
        condition = match.group(2)
        control_block = match.group(3)

        if control_statement in ['switch']:
            modified_block = add_fake_branches(control_block, num_fake_branches, indent_level=0)
            modified_code = modified_code.replace(control_block, modified_block, 1)
        elif control_block is not None:
            indent_level = len(re.search(r'\S', control_block).group())

            # 조건식 생성 및 가짜 분기문 추가
            random_condition = f'{condition} && ({random.randint(1, 10)} === {random.randint(1, 10)})'
            random_code = deadcodeInjection.generate_random_javascript(random.randint(1, 2))
            modified_block = add_fake_branches(control_block, num_fake_branches, indent_level=indent_level)
            modified_block = f"if ({random_condition}) {{\n{' ' * (indent_level + 2)}{random_code}\n{' ' * indent_level}}} else {{\n{modified_block}\n{' ' * indent_level}}}"

            modified_code = modified_code.replace(control_block, modified_block, 1)


    return modified_code