print("Hello Mars")

try:
    with open("mission_computer_main.log", "r") as f:
        contents = f.read()
        print(contents)
except FileNotFoundError:
    print("오류: 파일을 찾을 수 없습니다.")
except PermissionError:
    print("오류: 파일 읽기 권한이 없습니다.")
except Exception as e:
    print(f"알 수 없는 오류 발생: {e}")