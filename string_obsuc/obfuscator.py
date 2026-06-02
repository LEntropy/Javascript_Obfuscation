import re
import random
import sys
import base64
import json

def obfuscate_methods_names(code):
    pattern = r'console\.(\w+)\s*\('
    methods = set(re.findall(pattern, code)) # set(집합)으로 구현
    
    # methods를 javascript_code의 console 호출 부분으로 대체
    for method in methods:
        code = re.sub(pattern, f'console["{method}"](', code)  # 전체 매칭을 대체
    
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

def js_templete(orign_arr, obfus_arr,strings,code):
    
    base_encoder = '''
    function decoding(encodedString) {
    const padding = '='.repeat((4 - encodedString.length % 4) % 4);
    const base64 = (encodedString + padding)
        .replace(/-/g, '+')
        .replace(/_/g, '/');

    const rawData = atob(base64);
    const outputArray = new Uint8Array(rawData.length);

    for (let i = 0; i < rawData.length; ++i) {
        outputArray[i] = rawData.charCodeAt(i);
    };

    return new TextDecoder().decode(outputArray);
}
    '''
    
    random_number = random.randint(1, 99)
    rnd_obf0 = obfus_arr[0] + str(random_number)
    rnd_obf1 = obfus_arr[1] + str(random_number)
    #문자열 저장할 배열 생성
    #눈 속임용 배열 생성
    #templete_code = f"var {obfus_arr[1]} = [" + ",".join(str(base64.b64encode(item.encode('utf-8')).decode()) for item in orign_arr) + "];\n"
    #templete_code = f"var {obfus_arr[1]} = ['" + "','".join(str(base64.b64encode(item.replace('"', '').replace("'", '').encode('utf-8')).decode()) for item in orign_arr) + "'];\n"
    #templete_code = f"var {obfus_arr[1]} = ['" + "','".join(str(base64.b64encode(item.replace('"', '').replace("'", '').encode('utf-8')).decode('ascii')) for item in orign_arr) + "'];\n"
    templete_code = f"var {obfus_arr[1]} = ['" + "','".join(str(base64.b64encode(item.replace('"', '').replace("'", '').encode('utf-8')).decode('ascii')) for item in orign_arr) + "'];\n" + f'''   
    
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
    
    
    original_code = code
    insert_code = f'''\n
    var {rehash_arr[0]} = {obfus_arr[0]};\n
    '''
    #원본 코드 재배치
    position = 0 
    
    count = 0
    for string in strings:
        original_code = original_code.replace(string,"decoding("+rehash_arr[0]+"(0x{})".format(count)+")")
        
        count = count + 1
    original_code = original_code.replace("\"","")
    original_code = original_code.replace("\'","")
    
    modified_code = insert_code.join([original_code[:position], original_code[position:]])
    
    return base_encoder + templete_code + modified_code
