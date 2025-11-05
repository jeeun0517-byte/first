Python 3.14.0 (tags/v3.14.0:ebf955d, Oct  7 2025, 10:15:03) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
>>> # 구구단 출력 프로그램
... 
... # 사용자로부터 숫자 입력받기
... num = int(input("출력할 구구단의 단을 입력하세요 (1~9): "))
... 
... # 입력값 검증
... if 1 <= num <= 9:
...     print(f"\n--- {num}단 ---")
...     for i in range(1, 10):
...         print(f"{num} x {i} = {num * i}")
... else:
...     print("1부터 9 사이의 숫자만 입력하세요.")
