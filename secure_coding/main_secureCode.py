import sys
import json
import secureCode

arg = json.loads(sys.argv[1])

if arg["js_code"] == 0:#js_code 값이 0이면 파일 값을 읽어들여 data에 저장
    file = open("../"+arg["file_path"], "r",encoding='utf-8')
    data = file.read()
elif arg["file_path"] == 0:#full_path 값이 0이면 js_code 값을 읽어들여 data에 저장
    data = arg["js_code"]
else:
    print("Json_Data_Erorr")

javascript_code = str(data)
result = ""

insecure_functions = secureCode.find_insecure_functions(javascript_code)
if insecure_functions:
    result = (result + "[보안 취약 함수들을 찾았습니다]")
    for func in insecure_functions:
        result = (result + f"xss 보안 취약을 발견했습니다: \"{func}\"")

# SQL Injection 취약점 검증
sql_injection_vulnerabilities = secureCode.find_sql_injection_vulnerabilities(javascript_code)
if sql_injection_vulnerabilities:
    result = (result + "[SQL Injection 취약점을 발견했습니다]")
    for vulnerability in sql_injection_vulnerabilities:
        result = (result + f"취약한 코드: \"{vulnerability}\"")

# 파일 포함 관련 취약점 검증
file_inclusion_vulnerabilities = secureCode.find_potential_file_inclusion(javascript_code)
if file_inclusion_vulnerabilities:
    result = (result + "[파일 포함 관련 취약점을 발견했습니다]")
    for vulnerability in file_inclusion_vulnerabilities:
        result = (result + f"\t취약한 코드: \"{vulnerability}\"")

# 하드코딩된 인증 정보 검증
hardcoded_credentials = secureCode.find_hardcoded_credentials(javascript_code)
if hardcoded_credentials:
    result = (result + "[하드코딩된 인증 정보를 발견했습니다]")
    for credential in hardcoded_credentials:
        result = (result + f"\t취약한 코드: \"{credential[0]}: {credential[1]}\"")

# URL 유효성 검사 패턴
if secureCode.validate_url(javascript_code) == 1:
    result = (result + "[url 검증식이 존재합니다.]")
else:
    result = (result + "[url 검증식이 존재하지 않습니다.]")

#LDAP 검증식 확인
if secureCode.find_ldap_replacement(javascript_code):
    result = (result + "[LDAP 검증식이 존재합니다.]")
else:
    result = (result + "[LDAP 검증식이 존재하지 않습니다.]")

if arg["https"] == "on":
    javascript_code = secureCode.enforce_https(javascript_code)
if arg["xss"] == "on":
    javascript_code = secureCode.sanitize_code(javascript_code)


result = result + "\n" + javascript_code

print(result)
sys.exit()