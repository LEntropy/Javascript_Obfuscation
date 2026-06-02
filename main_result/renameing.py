import re

def obfuscate_variable_names(code):
    obfuscated_code = code
    mapping = {}

    var_variables = set(re.findall(r'\bvar\s+(\w+)\b', code)) #set(집합)으로 구현
    let_variables = set(re.findall(r'\blet\s+(\w+)\b', code))
    const_variables = set(re.findall(r'\bconst\s+(\w+)\b', code))
    function_variables = set(re.findall(r'\bfunction\s+(\w+)\b', code))
    # 정규식 표현으로 축약 가능할 거 같은데..

    variables = (var_variables | let_variables | const_variables | function_variables)

    #print(variables)

    for variable in variables:
        obfuscated_name = generate_obfuscated_name(variable)
        mapping[variable] = obfuscated_name
        obfuscated_code = obfuscated_code.replace(variable, obfuscated_name)
        # print(mapping) #To Check mapping
    return obfuscated_code

def obfuscate_parameter_names(code): #obfuscating parameters
    #function_regex = r'(function\s+\w*\([\w\s,]*\))'
    functions = re.findall(r'function\s+\w*\([\w\s,]*\)', code) #list type

    obfuscated_code = code

    for function in functions:
        parameter_names = re.findall(r'\b(\w+)\b', function.split('(')[1].split(')')[0]) #finding parameter name
        obfuscated_names = [generate_obfuscated_name(param) for param in parameter_names] #obfuscation parameter name

        for parameter, obfuscated_name in zip(parameter_names, obfuscated_names): #replacing
            obfuscated_code = obfuscated_code.replace(parameter, obfuscated_name)

    return obfuscated_code

def generate_obfuscated_name(variable):
    return "_" + str(hex(hash(variable))[1:10])

javascript_code='''
function hi() {
    var a = "Hello";
    let b = "World!";
    const c = "qqqq";
    console.log(a+b);
  };
  hi();
'''

print(obfuscate_variable_names(javascript_code))
