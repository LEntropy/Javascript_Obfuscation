import sys
import json

import deadcodeInjection
import simplify
import renameing
import controlFlow
import stringEncoding

arg = json.loads(sys.argv[1])

if arg["js_code"] == 0:#js_code 값이 0이면 파일 값을 읽어들여 data에 저장
    file = open(arg["file_path"], "r",encoding='utf-8')
    data = file.read()
elif arg["file_path"] == 0:#full_path 값이 0이면 js_code 값을 읽어들여 data에 저장
    data = arg["js_code"]
else:
    print("Json_Data_Erorr")

javascript_code = str(data)

if arg["control"] == "on":
    javascript_code == controlFlow.controlFlow(javascript_code, 1)
if arg["deadcode"] == "on":
    javascript_code = deadcodeInjection.inject_dead_code(javascript_code, 0.2) #daecode 함수 실행
if arg["instance"] == "on":
   javascript_code = renameing.obfuscate_parameter_names(javascript_code)
   javascript_code = renameing.obfuscate_variable_names(javascript_code) #instance rename 함수 실행
if arg["string"] == "on":
    javascript_code = stringEncoding.obfuscate_methods_names(javascript_code)
    javascript_code = stringEncoding.obfuscate_string_names(javascript_code)
if arg["simplify"] == "on":
    javascript_code = simplify.simplify_javascript(javascript_code) #simplify 함수 실행

print(javascript_code)
sys.exit()