import random
import string
def inject_dead_code(code, injection_rate):
    lines = code.split('\n')
    injected_code = []

    for line in lines:
        if random.random() <= injection_rate:
            injected_code.append(generate_random_javascript(3))
        injected_code.append(line)

    return '\n'.join(injected_code)

def generate_random_javascript(length):
    javascript_code = []

    for _ in range(length):
        code_type = random.choice(['statement', 'function'])

        if code_type == 'statement':
            for _ in range(1, 5):
                statement = generate_random_statement()
                javascript_code.append(statement)
        elif code_type == 'function':
            function = generate_random_function()
            javascript_code.append(function)

    return '\n'.join(javascript_code)


def generate_random_function():
    function_name = generate_random_variable_name()
    #argument_names = ', '.join(
    #    generate_random_variable_name() for _ in range(random.randint(0, 5)))  # count of param

    argument_count = random.randint(0, 5)
    argument_name_dict = dict()
    for x in range(argument_count):  # count of param
        argument_name_dict[generate_random_variable_name()] = x

    variables = generate_random_variables(7)
    selected_int_variables = select_int_variable(variables)

    total_dict = combine_dict(argument_name_dict, selected_int_variables)

    #argument_names = ', '.join(
    #    random.choice(list(selected_int_variables.keys())) for _ in range(random.randint(0, 5)))  # count of param

    argument_names = ', '.join(
        list(argument_name_dict.keys())[_] for _ in range(argument_count))

    function_head = ''
    function_body = '{'

    # generate function head
    function_type = random.randint(0, 2)
    if function_type == 0:
        function_head = "function " + function_name + "(" + argument_names + ") "
    elif function_type == 1:
        function_head = random.choice(
            ['var ', 'let ', 'const ']) + function_name + " = function(" + argument_names + ") "
    elif function_type == 2:
        function_head = random.choice(
            ['var ', 'let ', 'const ']) + function_name + " = (" + argument_names + ") => "

    #generate function body
    for tmp_key in variables.keys():  # 무작위 선언
        function_body = (function_body + "\n" + random.choice(["var ", "let "])+ str(tmp_key) + " = " + str(variables.get(tmp_key)) + ";")
    for _ in range(random.randint(0, 5)):  # 무작위 연산 생성
        function_body = (function_body + "\n" + str(generate_random_operate_lines(total_dict)))
    if random.randint(0, 9) > 2:  # 무작위 구문 생성
        function_body = (function_body + "\n" + str(generate_random_syntax(total_dict)))

    #generate last line
    last_line_flag = random.randint(0, 2)

    if last_line_flag == 0:
        function_body = (function_body + "\nreturn 0 \n}")
    elif last_line_flag == 1:
        function_body = (function_body + "\nreturn 1 \n}")
    else:
        function_body = (function_body + "\nreturn " + random.choice(str(total_dict.keys())) + "\n}")

    return function_head + function_body


def generate_random_operate(param_x='0', param_y='0', param_z='0'):  # Return Random_String_Operatingline
    random_operator = ''
    #print(" x :" + param_x + ' y :' + param_y + " z:" + param_z)
    if param_x == '0':
        tmp_flag = random.randint(0, 5)
        if tmp_flag == 0:
            return "console['log'](" + generate_random_variable_name() + ");"
        elif tmp_flag == 1:
            return "console['log'](" + str(generate_random_value()) + ");"
        elif tmp_flag == 2:
            return "alert('" + generate_random_variable_name() + "');"
        elif tmp_flag == 3:
            return "alert(" + str(generate_random_value()) + ");"
        elif tmp_flag == 4:
            return "console.log(" + str(generate_random_value()) + ");"
        else:
            return "console.log(" + generate_random_variable_name() + ");"
    elif param_y == '0':
        random_operator = random.choice(['++', '--'])
        if random.randint(0, 1) == 0:
            return random_operator + param_x + ";"
        else:
            return param_x + random_operator + ";"
    elif param_z == '0':
        random_operator = random.choice([' += ', ' -= '])
        return param_x + random_operator + param_y + ";"
    else:
        random_operator = random.choice([' + ', ' - ', ' % ', ' * ', ' / '])
        return param_z + " = " + param_x + random_operator + param_y + ";"


def generate_random_variables(count=5):  ################################################IMPORTANT######################
    variables = dict()
    for _ in range(random.randint(0, count)):  # 무작위 선언 생성
        tmp_var_name = generate_random_variable_name()
        tmp_var_value = generate_random_value()
        variables[tmp_var_name] = tmp_var_value
    return variables


def generate_random_variable_name():
    variable_name = ''.join(random.choice(string.ascii_lowercase) for _ in range(random.randint(3, 8)))
    return variable_name


def generate_random_value(type="random"):
    if type == "random":
        value_type = random.choice(['number', 'string', 'boolean'])  # add object?
        if value_type == 'number':
            value = random.randint(1, 150)
        elif value_type == 'string':
            value = "'" + ''.join(random.choice(string.ascii_letters) for _ in range(random.randint(3, 8))) + "'"
        elif value_type == 'boolean':
            value = random.choice(['true', 'false'])
    elif type == "number":
        value = random.randint(1, 150)
    elif type == "string":
        value = "'" + ''.join(random.choice(string.ascii_letters) for _ in range(random.randint(3, 8))) + "'"
    elif type == "boolean":
        value = random.choice(['true', 'false'])
    return value


def generate_random_statement(containConst=1):
    if containConst == 1:
        statement = random.choice(['var', 'let', 'const']) + ' ' + generate_random_variable_name() + ' = ' + str(
            generate_random_value()) + ';'
    else:
        statement = random.choice(['var', 'let']) + ' ' + generate_random_variable_name() + ' = ' + str(
            generate_random_value()) + ';'
    return statement


def generate_random_lines():
    lines = ''
    for _ in range(random.randint(0, 5)):  # 무작위 연산 생성
        lines = (lines + "\n" + generate_random_operate())


def combine_dict(param_variables_0, param_variables_1):
    result = dict()
    for tmp_key in param_variables_0:
        result[tmp_key] = param_variables_0[tmp_key]
    for tmp_key in param_variables_1:
        result[tmp_key] = param_variables_1[tmp_key]
    return result


def select_int_variable(param_variables):
    result = dict()
    for tmp_key in param_variables:
        if (str(type(param_variables[tmp_key])) == "<class 'int'>"):
            result[tmp_key] = param_variables.get(tmp_key)
    return result  # array


def select_random_name_inDict(param_variables):
    selected_random_value = random.choice(list(param_variables.keys()))
    return selected_random_value


def generate_random_operate_lines(param_variables):
    syntax = ''
    # print("generate_random_operate_lines param_variables : " + str(param_variables))
    if len(param_variables) == 0:
        syntax = (syntax + generate_random_operate())
    elif len(param_variables) == 1:
        # random_value_name = select_random_name_inDict(param_variables) ##
        random_value_name = param_variables.keys()
        # print("generate_random_operate_lines : random_value_name len 1" + str(random_value_name))

        if random.randint(0, 1) == 0:
            syntax = (syntax + generate_random_operate())
        else:
            syntax = (syntax + generate_random_operate(str(random_value_name), str(random.randint(0, 30))))
    else:
        random_value_name_0 = select_random_name_inDict(param_variables)
        random_value_name_1 = select_random_name_inDict(param_variables)

        while random_value_name_0 == random_value_name_1:
            random_value_name_0 = select_random_name_inDict(param_variables)
            random_value_name_1 = select_random_name_inDict(param_variables)  # 이상 없음

        # print('random_value_name_0 : ' + random_value_name_0)
        # print('random_value_name_1 : ' + random_value_name_1)

        tmp_random = random.randint(0, 3)
        # print(tmp_random)
        if tmp_random == 0:
            syntax = (syntax + generate_random_operate(param_x='0'))
        elif tmp_random == 1:
            syntax = (syntax + generate_random_operate(param_x=random_value_name_0,
                                                       param_y=str(random.randint(0, 30))))  ##tmp
        elif tmp_random == 2:
            syntax = (syntax + generate_random_operate(param_x=random_value_name_0, param_y=random_value_name_1))  ##tmp
        else:
            if random.randint(0, 1) == 0:
                syntax = (syntax + generate_random_operate(
                    param_x=str(random.randint(0, 30)), param_y=random_value_name_0, param_z=random_value_name_1))
            else:
                syntax = (syntax + generate_random_operate(
                    param_x=random_value_name_0, param_y=str(random.randint(0, 30)), param_z=random_value_name_1))

    return syntax


def generate_random_while(param_intValue_variables):
    syntax = '\nwhile'
    #print(param_intValue_variables)
    # param_intValue_variables = select_int_variable(param_variables)

    variables = generate_random_variables()

    combined_variables = combine_dict(variables, param_intValue_variables)
    combined_intValue_variables = select_int_variable(combined_variables)

    if len(param_intValue_variables) == 0:
        syntax = (syntax + '(' + random.choice(['1', 'ture']) + ') {')
    elif len(param_intValue_variables) == 1:
        while_case = random.randint(0, 2)
        if while_case == 0:
            syntax = (syntax + '(' + random.choice(param_intValue_variables.keys()) + ') {')  #
        elif while_case == 1:
            syntax = (syntax + '(' + random.choice(param_intValue_variables.keys()) + random.choice(
                ['>', '<', '<=', '>=', '==']) + str(
                random.randint(10, 50)) + ') {')  #
        elif while_case == 2:
            syntax = (syntax + '(!' + random.choice(list(param_intValue_variables.keys())) + ') {')  #
    else:

        tmp_condition_0 = random.choice(list(param_intValue_variables.keys()))
        tmp_condition_1 = random.choice(list(param_intValue_variables.keys()))

        while param_intValue_variables.get(tmp_condition_0) == param_intValue_variables.get(tmp_condition_1):
            tmp_condition_0 = random.choice(list(param_intValue_variables.keys()))
            tmp_condition_1 = random.choice(list(param_intValue_variables.keys()))

        if int(param_intValue_variables.get(tmp_condition_0)) < int(param_intValue_variables.get(tmp_condition_1)):
            syntax = (syntax + '(' + tmp_condition_0 + random.choice(
                [' < ', ' <= ', ' == ', ' != ']) + tmp_condition_1 + ') {')
        else:
            syntax = (syntax + '(' + tmp_condition_0 + random.choice(
                [' > ', ' >= ', ' == ', '!=']) + tmp_condition_1 + ') {')

    #print(combined_intValue_variables)

    for _ in range(random.randint(0, 5)):  # 무작위 연산 생성
        syntax = (syntax + "\n" + str(generate_random_operate_lines(combined_intValue_variables)))
    for tmp_key in variables.keys():  # 무작위 선언
        syntax = (syntax + "\n" + str(tmp_key) + " = " + str(variables.get(tmp_key)) + ";")
    if random.randint(0, 9) > 6:  # 무작위 구문 생성
        syntax = (syntax + "\n" + str(generate_random_syntax(combined_intValue_variables)))
    for _ in range(random.randint(0, 5)):  # 무작위 연산 생성
        syntax = (syntax + "\n" + str(generate_random_operate_lines(combined_intValue_variables)))
    if random.randint(0, 1) == 0:
        syntax = (syntax + "\nbreak")
    syntax = (syntax + '\n}')

    return syntax

def generate_random_for(param_intValue_variables):
    syntax = '\nfor ('

    # param_intValue_variables = select_int_variable(param_variables)

    variables = generate_random_variables()

    combined_variables = combine_dict(variables, param_intValue_variables)
    combined_intValue_variables = select_int_variable(combined_variables)

    if len(param_intValue_variables) == 0:
        tmp_variable_name = generate_random_variable_name()
        tmp = random.randint(0, 30)

        syntax = (syntax + ' (' + random.choice(['var ', 'let ']) + tmp_variable_name + ' = ' + str(tmp) + '; ')
        syntax = (syntax + tmp_variable_name + random.choice([' > ', ' < ', ' <= ', ' >= ', ' == ']) + str(tmp) + '; ')
        syntax = (syntax + tmp_variable_name + '++) {\n')

    elif len(param_intValue_variables) == 1:
        tmp_variable_name = generate_random_variable_name()  # 이거 이거.tmp...
        tmp = random.randint(0, 30)

        combined_intValue_variables[tmp_variable_name] = tmp
        tmp_flag_variable = param_intValue_variables.get(random.choice(list(param_intValue_variables.keys())))

        syntax = (syntax + ' (' + random.choice(['var ', 'let ']) + tmp_variable_name + ' = ' + str(tmp) + '; ')
        if tmp > tmp_flag_variable:
            syntax = (syntax + tmp_variable_name + random.choice([' < ', ' <= ', ' == ']) + str(tmp_flag_variable
                                                                                                ) + '; ')
            syntax = (syntax + tmp_variable_name + '--) {\n')
        elif tmp == tmp_flag_variable:
            syntax = (syntax + tmp_variable_name + random.choice([' > ', ' < ']) + str(tmp_flag_variable
                                                                                       ) + '; ')
            if random.randint(0, 1) == 0:
                syntax = (syntax + tmp_variable_name + '++) {\n')
            else:
                syntax = (syntax + tmp_variable_name + '--) {\n')
        else:
            syntax = (syntax + tmp_variable_name + random.choice([' > ', ' >= ', ' == ']) + str(tmp_flag_variable
                                                                                                ) + '; ')
            syntax = (syntax + tmp_variable_name + '++) {\n')
    else:
        tmp_condition_0 = random.choice(list(param_intValue_variables.keys()))
        tmp_condition_1 = random.choice(list(param_intValue_variables.keys()))

        while tmp_condition_1 == tmp_condition_0:
            tmp_condition_0 = random.choice(list(param_intValue_variables.keys()))
            tmp_condition_1 = random.choice(list(param_intValue_variables.keys()))

        syntax = (syntax + tmp_condition_0 + '; ')

        if int(param_intValue_variables.get(tmp_condition_0)) < int(param_intValue_variables.get(tmp_condition_1)):
            syntax = (syntax + tmp_condition_0 + random.choice(
                [' < ', ' <= ', ' == ', ' != ']) + tmp_condition_1 + '; ')
            syntax = (syntax + tmp_condition_0 + "++) {")
        else:
            syntax = (syntax + tmp_condition_0 + random.choice(
                [' > ', ' >= ', ' == ', '!=']) + tmp_condition_1 + '; ')
            syntax = (syntax + tmp_condition_0 + "--) {")

    for _ in range(random.randint(0, 5)):  # 무작위 연산 생성
        syntax = (syntax + "\n" + str(generate_random_operate_lines(combined_intValue_variables)))
    for tmp_key in variables.keys():  # 무작위 선언
        syntax = (syntax + "\n" + str(tmp_key) + " = " + str(variables.get(tmp_key)) + ";")
    if random.randint(0, 9) > 6:  # 무작위 구문 생성
        syntax = (syntax + "\n" + str(generate_random_syntax(combined_intValue_variables)))
    for _ in range(random.randint(0, 5)):  # 무작위 연산 생성
        syntax = (syntax + "\n" + str(generate_random_operate_lines(combined_intValue_variables)))
    if random.randint(0, 1) == 0:
        syntax = (syntax + "\nbreak")
    syntax = (syntax + '\n}')

    return syntax

def generate_random_if(param_intValue_variables):
    syntax = '\nif ('

    # param_intValue_variables = select_int_variable(param_variables)

    variables = generate_random_variables()

    combined_variables = combine_dict(variables, param_intValue_variables)
    combined_intValue_variables = select_int_variable(combined_variables)

    if len(param_intValue_variables) == 0:
        syntax = ''
        syntax = (syntax + str(generate_random_syntax(combined_intValue_variables)))
    elif len(param_intValue_variables) == 1:
        tmp_condition = random.choice(list(param_intValue_variables.keys()))
        tmp = random.randint(0, 50)
        syntax = (syntax + tmp_condition + random.choice([' > ', ' < ', ' <= ', ' >= ', ' == ', ' != ']) + tmp + ") {")
    else:
        tmp_condition_0 = random.choice(list(param_intValue_variables.keys()))
        tmp_condition_1 = random.choice(list(param_intValue_variables.keys()))

        while tmp_condition_0 == tmp_condition_1:
            tmp_condition_0 = random.choice(list(param_intValue_variables.keys()))
            tmp_condition_1 = random.choice(list(param_intValue_variables.keys()))

        syntax = (syntax + tmp_condition_0 + random.choice([' > ', ' < ', ' <= ', ' >= ', ' == ', ' != ']) + tmp_condition_1 + ") {")

    for _ in range(random.randint(0, 5)):  # 무작위 연산 생성
        syntax = (syntax + "\n" + str(generate_random_operate_lines(combined_intValue_variables)))
    for tmp_key in variables.keys():  # 무작위 선언
        syntax = (syntax + "\n" + str(tmp_key) + " = " + str(variables.get(tmp_key)) + ";")
    if random.randint(0, 9) > 6:  # 무작위 구문 생성
        syntax = (syntax + "\n" + str(generate_random_syntax(combined_intValue_variables)))
    for _ in range(random.randint(0, 5)):  # 무작위 연산 생성
        syntax = (syntax + "\n" + str(generate_random_operate_lines(combined_intValue_variables)))
    syntax = (syntax + '\n}')

    return syntax

def generate_random_switch(param_intValue_variables):
    syntax = '\nswitch ('

    # param_intValue_variables = select_int_variable(param_variables)

    variables = generate_random_variables()

    combined_variables = combine_dict(variables, param_intValue_variables)
    combined_intValue_variables = select_int_variable(combined_variables)

    if len(param_intValue_variables) == 0:
        syntax = ''
        syntax = (syntax + str(generate_random_syntax(combined_intValue_variables)))
    else:
        tmp_condition = random.choice(list(param_intValue_variables.keys()))

        syntax = (syntax + tmp_condition + ") {")

        for _ in range(random.randint(1, 10)):
            syntax = (syntax + "\ncase " + str(random.randint(0, 100)) + ":")
            for _ in range(random.randint(0, 3)):  # 무작위 연산 생성
                syntax = (syntax + "\n" + str(generate_random_operate_lines(combined_intValue_variables)))
            for tmp_key in variables.keys():  # 무작위 선언
                syntax = (syntax + "\n" + str(tmp_key) + " = " + str(variables.get(tmp_key)) + ";")
            if random.randint(0, 9) > 6:  # 무작위 구문 생성
                syntax = (syntax + "\n" + str(generate_random_syntax(combined_intValue_variables)))
            for _ in range(random.randint(0, 5)):  # 무작위 연산 생성
                syntax = (syntax + "\n" + str(generate_random_operate_lines(combined_intValue_variables)))
            syntax = (syntax + "\nbreak;")
        syntax = (syntax + '\n}')
    return syntax

# syntax = (syntax + ' (' + random.choice(['var ', 'let ']) + tmp_variable_name + ' = ' + str(tmp) + '; ')
#    syntax = (syntax + tmp_variable_name + random.choice([' > ', ' < ', ' <= ', ' >= ', ' == ']) + str(
#        condition_0) + '; ')
#    syntax = (syntax + tmp_variable_name + '++;) {\n')


def generate_random_syntax(param_variables):
    variables = generate_random_variables(8)
    syntax = ""
    #int_variable_names = []

    combined_dict = combine_dict(variables, param_variables)
    #print(combined_dict)
    select_int_variable(combined_dict)
    selected_int_variables = select_int_variable(combined_dict)

    syntax_type = random.choice(["while", "for", "if", "switch"])

    if syntax_type == "while":
        syntax = (syntax + generate_random_while(selected_int_variables))
    elif syntax_type == "for":
        syntax = (syntax + generate_random_for(selected_int_variables))
    elif syntax_type == "if":
        syntax = (syntax + generate_random_if(selected_int_variables))
    elif syntax_type == "switch":
        syntax = (syntax + generate_random_switch(selected_int_variables))

    return syntax



# Example usage
javascript_code = '''
var firstName = 'John';
var lastName = 'Doe';
const middleName = 'H.';

//정규표현식 동작 확인
let justvar = 'y'; 
let varJust = 'x';
let avara = 'z';

function hi(num1, num2, num3) {
    console['log'](num1 + num2 + num3)
}

function hello(num1, num2) {
    return num1 + num2
}

function greet() {
    console.log('Hello, ' + firstName + ' ' + lastName);
}

greet();
'''

injected_code = inject_dead_code(javascript_code, 0.2)  # Inject with a 50% probability
print(injected_code)