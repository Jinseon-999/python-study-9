# [파이썬 퀴즈16 - 예외 처리 / 모듈]


# 문제1)
# 두 숫자와 연산자(+, -, *, /)를 입력 받아서 계산 결과를 출력하는 계산기를 만드세요.
# - 숫자가 아닌 값을 입력하면 '숫자를 입력하세요'
# - 0으로 나누면 '0으로 나눌 수 없습니다'
# - 지원하지 않는 연산자면 직접 ValueError 를 발생시켜 '지원하지 않는 연산자' 출력
# 'q' 를 입력할 때까지 반복합니다.
# 입력 예) 10 / 3


while True:    
    num = input("계산식 입력(ex 10 / 5)(q:종료): ")

    if num == 'q':
        print("종료합니다")
        break

    data = num.split()
        
    if len(data) != 3:
        print("두 숫자와 연산자를 입력하세요.")
        continue        
    
    try:
        num1 = float(data[0])
        op = data[1]
        num2 = float(data[2])
        
        if op == '+':
            result = num1 + num2
        elif op == '-':
            result = num1 - num2
        elif op == '*':
            result = num1 * num2
        elif op == '/':
            if num2 == 0:
                print("0으로 나눌수없습니다.")
                continue
            result = num1 / num2
        else:
            raise ValueError("지원하지 않는 연산자")
        
        print(f'{num1} {op} {num2}={result}')

    except ValueError as e:
        if str(e) == "지원하지 않는 연산자":
            print(e)
        else:
            print("숫자를 입력하세요")

# 문제2)
# quiz16 폴더에 lotto.py 모듈을 만들고
# - make_numbers(count=6) : 1~45 중 중복 없는 번호를 정렬해서 반환
# - check(my, win) : 맞은 개수 반환
# quiz16.py 에서 import 해서 5게임을 만들고 당첨 번호와 비교한 결과를 출력하세요.

import lotto

win = lotto.make_numbers()

print("당첨 번호:", win)

for i in range(5):
    my = lotto.make_numbers()
    result = lotto.check(my, win)


print(f"{i+1}게임: {my} → {result}개 일치")