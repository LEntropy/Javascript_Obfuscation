import re

def obfuscate_methods_names(code):
    pattern = r'console\.(\w+)\s*\('
    methods = set(re.findall(pattern, code))  # set(집합)으로 구현
    
    
    # methods를 javascript_code의 console 호출 부분으로 대체
    for method in methods:
        code = code.replace("."+method, "[\""+method+"\"]")

    return code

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

code = obfuscate_methods_names(javascript_code)
print(code)