# 문제1)
# 파일 경로 'C:\\Users\\dojang\\AppData\\Local\\Programs\\Python\\Python36\\python.exe' 에서
# 파일 이름 'python.exe' 만 출력하세요. (split 사용)

route = 'C:\\Users\\dojang\\AppData\\Local\\Programs\\Python\\Python36\\python.exe'
print(route.split("\\")[-1])

# 문제2)
# 문장을 입력 받아서
# - 공백을 제외한 글자 수
# - 단어 수
# - 'the' 가 몇 번 나오는지 (대소문자 구분 없이, 단어 단위)
# 를 출력하세요.

# 단어
# There is the other theme in THE theater

inp = input("문자입력: ")

inp2 = inp.replace(' ', '')
# print(inp2)
print("공백을 제외한 글자 수: ", len(inp2))

the_count = 0
inp3 = inp.lower().split()
print("단어수: ", len(inp3)) 

for count in inp3:
    if count == 'the':
        the_count += 1
print("'the'가 몇 번 나오는지: ", the_count)

# 문제3)
# 전화번호를 '010-1234-5678' 형식으로 입력 받아서
# 가운데 4자리를 **** 로 바꿔 출력하세요. → 010-****-5678

num = input("전화번호를 입력하세요 (- 포함): ")

num2 = num.split('-')
num2[1] = '****'
print('-'.join(num2))


# 문제4)
# 상품명과 가격을 '상품명:가격' 형식으로 콤마로 구분해 입력 받아서
# 아래처럼 영수증 형태로 출력하세요.
# 입력 예) 사과:3000,우유:2500,빵:4200
# 출력 예)
# 사과          3,000원
# 우유          2,500원
# 빵            4,200원
# ------------------------
# 합계          9,700원

product = '사과:3000,우유:2500,빵:4200'#input("상품명:가격, 상품명:가격 형식으로 입력: ")

split_product = product.split(",")
total_price = 0

for item in split_product:
    name, price = item.split(":")
    price = int(price)
    total_price += price

    print(f'{name:<10}{price:>10,}원')
print('-' * 25)
print(f'{"합계":<10}{total_price:>10,}원')    