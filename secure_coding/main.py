import sys
import json

import deadcodeInjection
import simplify
import renameing
import controlFlow
import stringEncoding

arg = json.loads(sys.argv[1])

if arg["js_code"] == 0:#js_code 값이 0이면 파일 값을 읽어들여 data에 저장
    file = open("../"+arg["file_path"], "r",encoding='utf-8')
    data = file.read()
elif arg["file_path"] == 0:#full_path 값이 0이면 js_code 값을 읽어들여 data에 저장
    data = arg["js_code"]
else:
    print("Json_Data_Erorr")

code = str(data)

if arg["control"] == "on":
    print("print") #control flow 함수 실행
    
if arg["deadcode"] == "on":
   code = deadcodeInjection.inject_dead_code(code, 0.2) #daecode 함수 실행
if arg["instance"] == "on":
   code = renameing.obfuscate_variable_names(code) #instance rename 함수 실행
   code = renameing.obfuscate_parameter_names(code)
if arg["string"] == "on":
    code = stringEncoding.obfuscate_methods_names(code)
    code = stringEncoding.obfuscate_string_names(code)
if arg["simplify"] == "on":
    code = simplify.simplify_javascript(code) #simplify 함수 실행

print(code)
sys.exit()
