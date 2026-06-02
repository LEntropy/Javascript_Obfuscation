import re
import random
import sys
def obfuscate_methods_names(code):
    pattern = r'console\.(\w+)\s*\('
    methods = set(re.findall(pattern, code))  # set(집합)으로 구현
    
    
    # methods를 javascript_code의 console 호출 부분으로 대체
    for method in methods:
        code = code.replace("."+method, "[\""+method+"\"]")

    return code

def obfuscate_string_names(code):
    obfuscated_code = code
    orign_arr = []#원본 문자열 저장
    obfus_arr = []#난독화 문자열 저장
    
    pattern = r'["\']\s*.*?\s*["\']'
    strings = set(re.findall(pattern, code)) #set(집합)으로 구현
    
    
    for string in strings:
        orign_arr.append(string)
        obfuscated_name = generate_obfuscated_name(string,7)
        obfus_arr.append(obfuscated_name)
        obfuscated_code = obfuscated_code.replace(string, obfuscated_name)

    
    return js_templete(orign_arr, obfus_arr,strings)

def generate_obfuscated_name(string,num):
    return "_"+str(hex(hash(string)))[1:num]

def js_templete(orign_arr, obfus_arr,strings):
    
    random_number = random.randint(1, 99)
    rnd_obf0 = obfus_arr[0] + str(random_number)
    rnd_obf1 = obfus_arr[1] + str(random_number)
    
    templete_code = f"var {obfus_arr[1]} = [" + ",".join(str(item) for item in orign_arr) + "];\n" + f'''   
    
    var {obfus_arr[0]} = function({rnd_obf0}, {rnd_obf1}){{
        {rnd_obf0} = {rnd_obf0} -0x0;
        var {rnd_obf1} = {obfus_arr[1]}[{rnd_obf0}];
        return {rnd_obf1};
        }};
    '''
    
    rehash_arr = []
    
    for string in strings:
        obfuscated_name = generate_obfuscated_name(string,10)
        rehash_arr.append(obfuscated_name)
    
    
    original_code = javascript_code
    insert_code = f'''\n
    var {rehash_arr[0]} = {obfus_arr[0]};\n
    '''

    position = 0 
    
    count = 0
    for string in strings:
        original_code = original_code.replace(string, rehash_arr[0]+"(0x{})".format(count))
        
        count = count + 1
    original_code = original_code.replace("\"","")
    original_code = original_code.replace("\'","")
    
    modified_code = insert_code.join([original_code[:position], original_code[position:]])
    
    return templete_code + modified_code


if len(sys.argv) > 1:
    #javascript_code = sys.argv[1]
    a=1
javascript_code = '''
var firstName = 'John';
var lastName = 'Doe';
const middleName = 'H.';

// 정규표현식 동작 확인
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

function hidd() {
    var a = "Hello";
    var b = "World!";
    console.log(a+b);
}

hidd();
greet();

console.log("hello")
    '''

javascript_code = obfuscate_methods_names(javascript_code)
code = obfuscate_string_names(javascript_code)
print(code)
sys.exit()