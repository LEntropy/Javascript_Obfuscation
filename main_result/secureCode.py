import re
import json

def find_insecure_functions(js_code):
    insecure_functions = ['eval', 'innerHTML', 'outerHTML', 'insertAdjacentHTML']
    found_functions = [func for func in insecure_functions if func in js_code]
    return found_functions

def filter_xss_vulnerable_code(js_code):
    pattern = r'<script\b[^<]*(?:(?!<\/script>)<[^<]*)*<\/script>'
    filtered_code = re.sub(pattern, '', js_code)
    return filtered_code

def sanitize_code(js_code):
    sanitized_code = filter_xss_vulnerable_code(js_code)
    return sanitized_code

def find_sql_injection_vulnerabilities(js_code):
    pattern = r'\w+\s*=\s*["\']\s*\+[^+]+[^;\n]*["\']'
    potential_vulnerabilities = re.findall(pattern, js_code)
    return potential_vulnerabilities

def find_potential_file_inclusion(js_code):
    pattern = r'include\s*\(\s*[\'"](.*?)[\'"]\s*\)'
    potential_vulnerabilities = re.findall(pattern, js_code)
    safe_vulnerabilities = [vuln for vuln in potential_vulnerabilities if not vuln.startswith('http://')]
    return safe_vulnerabilities

def find_hardcoded_credentials(js_code):
    pattern = r'[\'"](user|password|key|token)[\'"]\s*:\s*[\'"](.*?)[\'"]'
    potential_vulnerabilities = re.findall(pattern, js_code, re.IGNORECASE)
    return potential_vulnerabilities

def parse_json_safely(js_code):
    pattern = r'JSON.parse\s*\(\s*[\'"](.*?)[\'"]\s*\)'
    json_parses = re.findall(pattern, js_code)
    for parse_expression in json_parses:
        safe_parse_code = f'try {{ var parsedData = JSON.parse(\'{parse_expression.replace("\'", "\\\\\'")}\'); }} catch (e) {{ console.error("JSON 파싱 에러:", e); }}'
        js_code = js_code.replace(parse_expression, safe_parse_code)
    return js_code

def enforce_https(js_code):
    pattern = r'http://'
    secure_code = re.sub(pattern, 'https://', js_code)
    return secure_code

# 자바스크립트 예제
javascript_example = """
// 자바스크립트 예제 코드
var message = "Hello, world!";
document.write("<p>" + message + "</p>");
var password = "mySecretPassword";
var userData = {
  user: "alice",
  password: "securePwd123"
};
JSON.parse('{"key": "value"}');
"""

# 보안 취약 함수들을 찾기
insecure_functions = find_insecure_functions(javascript_example)
if insecure_functions:
    print("보안 취약 함수들을 찾았습니다:")
    for func in insecure_functions:
        print(f"xss 보안 취약을 발견했습니다: {func}")

# SQL Injection 취약점 검증
sql_injection_vulnerabilities = find_sql_injection_vulnerabilities(javascript_example)
if sql_injection_vulnerabilities:
    print("SQL Injection 취약점을 발견했습니다:")
    for vulnerability in sql_injection_vulnerabilities:
        print(f"취약한 코드: {vulnerability}")

# 파일 포함 관련 취약점 검증
file_inclusion_vulnerabilities = find_potential_file_inclusion(javascript_example)
if file_inclusion_vulnerabilities:
    print("파일 포함 관련 취약점을 발견했습니다:")
    for vulnerability in file_inclusion_vulnerabilities:
        print(f"취약한 코드: {vulnerability}")

# 하드코딩된 인증 정보 검증
hardcoded_credentials = find_hardcoded_credentials(javascript_example)
if hardcoded_credentials:
    print("하드코딩된 인증 정보를 발견했습니다:")
    for credential in hardcoded_credentials:
        print(f"취약한 코드: {credential[0]}: {credential[1]}")

# JSON 파싱 안전한 사용 적용
javascript_example = parse_json_safely(javascript_example)

# HTTPS 사용 강제 적용
javascript_example = enforce_https(javascript_example)

# XSS 공격을 방지한 자바스크립트 코드 출력
sanitized_code = sanitize_code(javascript_example)
print("XSS 공격을 방지한 자바스크립트 코드:")
print(sanitized_code)