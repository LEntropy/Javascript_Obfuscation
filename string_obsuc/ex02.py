import re

if __name__ == '__main__':
    print('Renameing')

def obfuscate_variable_names(code):
    obfuscated_code = code
    mapping = {}
    
    pattern = r"(?<![\"'])['\"](?!['\"])(.*?)(?<![\"'])['\"](?!['\"])(?!\s)[^\"\']"
    strings = set(re.findall(pattern, code)) #set(집합)으로 구현
    print(strings)
    
    for string in strings:
        obfuscated_name = generate_obfuscated_name(string)
        mapping[string] = obfuscated_name
        #print(mapping)
        obfuscated_code = obfuscated_code.replace(string, obfuscated_name)

    return obfuscated_code

def generate_obfuscated_name(string):
    return str(hex(hash(string)))[1:7]

# Example usage
javascript_code = '''
function hi() {
    var a = "Hello";
    var b = "World!";
    console.log(a+b);
  }
  hi();
'''

code = obfuscate_variable_names(javascript_code)
print(code)