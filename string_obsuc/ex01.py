import re

if __name__ == '__main__':
    print('Renameing')

def obfuscate_variable_names(code):
    obfuscated_code = code
    mapping = {}

    var_variables = set(re.findall(r'\bvar\s+(\w+)\b', code)) #set(집합)으로 구현
    let_variables = set(re.findall(r'\blet\s+(\w+)\b', code))
    const_variables = set(re.findall(r'\bconst\s+(\w+)\b', code))
    function_variables = set(re.findall(r'\bfunction\s+(\w+)\b', code))
    #정규식 표현으로 축약 가능할 거 같은데..
    
    variables = (var_variables | let_variables | const_variables | function_variables)

    print(variables)

    for variable in variables:
        obfuscated_name = generate_obfuscated_name(variable)
        mapping[variable] = obfuscated_name
        #print(mapping)
        obfuscated_code = obfuscated_code.replace(variable, obfuscated_name)

    return obfuscated_code

def generate_obfuscated_name(variable):
    return str(hex(hash(variable)))[1:10]

# Example usage
javascript_code = '''
var firstName = 'John';
var lastName = 'Doe';
const middleName = 'H.';

//정규표현식 동작 확인
let justvar = 'y'; 
let varJust = 'x';
let avara = 'z';

function greet() {
    console.log('Hello, ' + firstName + ' ' + lastName);
}

greet();
'''

code = obfuscate_variable_names(javascript_code)
print(code)