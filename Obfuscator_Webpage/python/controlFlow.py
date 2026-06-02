import re
import random

def add_fake_branches(control_block, num_fake_branches, indent_level):
    modified_control_block = control_block
    for _ in range(num_fake_branches):
        random_code = f"console.log('랜덤한 숫자: {random.randint(1, 100)}');"

        
        random_condition = f'({random.randint(2, 100)} > 1 && {random.randint(2, 100)} < 0)'

        modified_control_block += f'\n{" " * indent_level}if ({random_condition}) {{'
        modified_control_block += f'\n{" " * (indent_level + 2)}{random_code}'
        modified_control_block += f'\n{" " * indent_level}}}'

    return modified_control_block
 
def controlFlow(javascript_code, num_fake_branches=1):
    control_statement_pattern = r'(if|else if|else|while|for|do|switch)\s*\(([^()]+)\)\s*(\{[^{}]*\})?'

    matches = list(re.finditer(control_statement_pattern, javascript_code))
    if not matches:
        return "제어문을 찾지 못했습니다."

    modified_code = javascript_code

    for match in reversed(matches):
        control_statement = match.group(1)
        condition = match.group(2)
        control_block = match.group(3)

        if control_statement in ['switch']:
            modified_block = add_fake_branches(control_block, num_fake_branches, indent_level=0)
            modified_code = modified_code.replace(control_block, modified_block, 1)
        elif control_block is not None:
            indent_level = len(re.search(r'\S', control_block).group())

            random_condition = f'{condition} && ({random.randint(1, 5)} === {random.randint(6, 10)})'
            random_code = f"console.log('가짜 분기문 실행:', {random.randint(1, 100)});"
            modified_block = add_fake_branches(control_block, num_fake_branches, indent_level=indent_level)

            if control_statement != "else":
                modified_block = f"if ({random_condition}) {{\n{' ' * (indent_level + 2)}{random_code}\n{' ' * indent_level}}} else {{\n{modified_block}\n{' ' * indent_level}}}"
            else:
                modified_block = f"{modified_block}\n{' ' * (indent_level + 2)}{random_code}"

            modified_code = modified_code.replace(control_block, modified_block, 1)

    result = f"원래 자바스크립트 코드:\n{javascript_code}\n\n난독화된 자바스크립트 코드:\n{modified_code}"
    return result

javascript_code = '''
function add(a, b) {
  return a + b;
}

function subtract(a, b) {
  return a - b;
}

if (x > y) {
  if (x > z) {
    console.log('x is the greatest');
  } else {
    console.log('z is the greatest');
  }
} else {
  console.log('y is greater than or equal to x');
}

for (let i = 0; i < 5; i++) {
  console.log('Loop iteration:', i);
  if (i === 2) {
    console.log('i is 2');
  }
}

let count = 0;
while (count < 3) {
  console.log('Count:', count);
  count++;
  if (count === 2) {
    console.log('count is 2');
  }
}

let num = 2;
switch (num) {
  case 1:
    console.log('Number is 1');
    break;
  case 2:
    console.log('Number is 2');
    break;
  default:
    console.log('Number is neither 1 nor 2');
}

'''

num_fake_branches = 2
result = controlFlow(javascript_code, num_fake_branches)
if result:
    print(result)
