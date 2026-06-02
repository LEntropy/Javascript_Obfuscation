import sys
import json

def main():
    if len(sys.argv) != 2:
        print("Usage: python script.py <json_string>")
        return

    json_string = sys.argv[1]
    
    try:
        # JSON 문자열 파싱
        data = json.loads(json_string)
        # 파싱된 데이터 출력
        print(json.dumps(data, indent=2))
    except json.JSONDecodeError as e:
        print("Error: Invalid JSON format.")
        print(e)

if __name__ == "__main__":
    main()