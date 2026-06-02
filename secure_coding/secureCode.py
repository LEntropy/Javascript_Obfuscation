import re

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

def enforce_https(js_code):
    pattern = r'http://'
    secure_code = re.sub(pattern, 'https://', js_code)
    return secure_code

def validate_url(js_code):
    #  URL 유효성 검사 패턴
    pattern = r'^(((http(s?))\:\/\/)?)([0-9a-zA-Z\-]+\.)+[a-zA-Z]{2,6}(\:[0-9]+)?(\/\S*)?$'
    if re.match(pattern, js_code):
        return 1
        #print("url 검증식이 존재합니다.")
    else:
        return 0
        #print("url 검증식이 존재하지 않습니다.")

def find_ldap_replacement(js_code):
    pattern = r'\b(?:\w+)\s*=\s*(?:new\s+RegExp\((?:[\'"]).*(?i:ldap).*(?:[\'"])\))'
    if re.search(pattern, js_code):
        return True