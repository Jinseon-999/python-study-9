# [파이썬 주말 실습 과제]
# 지금까지 배운 조건문, 반복문, 리스트, 2차원 리스트, 문자열 메서드, 딕셔너리를 활용해 풀어보세요.

# ──────────────────────────────
# 문제1) 비밀번호 검사기 [문자열 메서드, 조건문, while]
# 비밀번호를 입력 받아서 아래 규칙을 모두 지키는지 검사하세요.
# - 8자 이상
# - 공백 포함 불가
# - 숫자 1개 이상 포함
# - 영문자 1개 이상 포함
# 지키지 않은 규칙을 모두 출력하고, 통과할 때까지 다시 입력 받으세요.

# 입력 예) abc 123
# 출력 예)
# 8자 이상이어야 합니다
# 공백을 포함할 수 없습니다
# 입력 예) abcdefgh
# 출력 예)
# 숫자를 1개 이상 포함해야 합니다
# 입력 예) pass1234
# 출력 예)
# 사용 가능한 비밀번호입니다

# 패스워드 규칙 
while True:
    pw = input("8자 이상, 공백불가, 영문자 1개 이상, 숫자 1개 이상 비밀번호 입력: ")
    # 8자 이상
    if len(pw) < 8:     # 8 보다 작을경우 
        print("8자 이상이어야 합니다")
    # 공백 불가          
    if " " in pw:       # 공백이 포함될 경우
        print("공백을 포함할 수 없습니다")
    
    # 숫자, 영문자 1개이상
    pass_num = False
    pass_eng = False

    for num in pw:      # 숫자 확인
        if num.isdigit():
            pass_num = True

    if pass_num == False:
        print("숫자를 1개 이상 포함해야 합니다")

    for eng in pw:      # 영문자 확인
        if eng.isalpha():
            pass_eng = True

    if pass_eng == False:
        print("영문자 1개 이상 포함해야 합니다")

    # if len(pw) >= 8 and " " not in pw and pass_num == True and pass_eng == True:
    if len(pw) >= 8 and " " not in pw and pass_num and pass_eng:
        print("사용 가능한 비밀번호입니다")
        break

# ──────────────────────────────
# 문제2) 단어 빈도 세기 [문자열 메서드, 딕셔너리, for]
# s = 'Python is fun. Python is easy! Learning python is FUN?'
# - 문장부호(. , ! ?)를 제거하고 대소문자를 구분하지 않도록 바꾸세요.
# - 각 단어가 몇 번 나왔는지 딕셔너리로 세서 출력하세요.
# - 가장 많이 나온 단어와 횟수를 출력하세요. (동점이면 먼저 나온 단어)

# 출력 예)
# python 3
# is 3
# fun 2
# easy 1
# learning 1
# 가장 많이 나온 단어: python 3

s = 'Python is fun. Python is easy! Learning python is FUN?'

# 소문자로    
s1= s.lower()
#print(s1)

# 특수문자 제거
s2 = s1.replace(".", "").replace("!", "").replace("?", "")
#print(s2)

# 딕셔너리 - 각 단어별 횟수
word_count = {}

for word in s2.split():
    word_count[word] = word_count.get(word,0) + 1
#print(word_count)

# 딕셔너리 {단어:개수} 단어에 저장 후  max 뽑기

max_word = ""
max_count = 0

for word, count in word_count.items():
    # 단어, 횟수 출력
    print(word, count)

    if count > max_count:
        max_count = count
        max_word = word
    # max 출력
print("가장 많이 나온 단어: ", max_word, max_count)

# ──────────────────────────────
# 문제3) 소수 찾기 [중첩 반복, break, for-else]
# 숫자 N을 입력 받아서 2부터 N까지의 소수(1과 자기 자신으로만 나누어떨어지는 수)를
# 리스트에 담아 출력하고, 개수도 출력하세요.

# 입력 예) 30
# 출력 예)
# [2, 3, 5, 7, 11, 13, 17, 19, 23, 29]
# 소수의 개수: 10


N = int(input("숫자 입력: "))
num_list = []

for num in range(2, N + 1):
    for i in range(2, num):
        if num % i == 0:
            break
    else:
        num_list.append(num)

print(num_list)
print("소수의 개수:", len(num_list))

# ──────────────────────────────
# 문제4) 좌석 예약 [2차원 리스트, while, 조건문]
# 3행 5열 좌석을 모두 'O'(빈 좌석)로 만드세요.
# '행 열' 을 입력 받아 예약하고 'X' 로 바꾸세요. 'q' 를 입력하면 종료합니다.
# - 이미 예약된 좌석이면 '이미 예약된 좌석입니다'
# - 범위를 벗어나면 '없는 좌석입니다'
# 종료할 때 좌석표와 남은 좌석 수를 출력하세요.

# 입력 예) 1 2 → 1행 2열 예약 완료
# 입력 예) 1 2 → 이미 예약된 좌석입니다
# 입력 예) 4 1 → 없는 좌석입니다
# 입력 예) 3 5 → 3행 5열 예약 완료
# 입력 예) q
# 출력 예)
# 1행: O X O O O
# 2행: O O O O O
# 3행: O O O O X
# 남은 좌석: 13

# 3행 5열 O (빈 좌석)
seats = [
    ["O", "O", "O", "O", "O"],
    ["O", "O", "O", "O", "O"],
    ["O", "O", "O", "O", "O"]
    ]

while True:
    choice = input("예약할 좌석 입력 (행 열), 종료는 q: ")

# 예약 입력 / q 입력시 종료
    if choice == "q":
        break
    # 행  열 
    row, col = map(int, choice.split())
    # 좌석 범위 if not ((1<=row<=3) and (1<=col<=5)):
    if row < 1 or row > 3 or col < 1 or col > 5:
        print("없는 좌석입니다")
        continue
    # 예약시  "O", "X" 표시
    if seats[row - 1][col - 1] == "X":
        print("이미 예약된 좌석입니다")
        continue
    # 진짜 예약 가능한 상태
    seats[row - 1][col - 1] = "X"
    print("예약 완료")

# 좌석표 출력
for i in range(3):
    print(i + 1, "행:", *seats[i])

# 남은 좌석 계산
total = 0

for row in seats:
    total += row.count("O")

print("남은 좌석:", total)

# ──────────────────────────────
# 문제5) 출석부 비교 [리스트, in / not in]
# mon = ['김철수', '이영희', '박민수', '최지우', '정하늘']
# tue = ['이영희', '최지우', '한별', '김철수', '오세훈']
# 아래 항목을 각각 리스트로 만들어 출력하세요. (원래 순서 유지)
# - 이틀 모두 출석한 학생
# - 월요일에만 출석한 학생
# - 화요일에만 출석한 학생
# - 한 번이라도 출석한 학생 수

# 출력 예)
# 이틀 모두: ['김철수', '이영희', '최지우']
# 월요일만: ['박민수', '정하늘']
# 화요일만: ['한별', '오세훈']
# 출석한 학생 수: 7

mon = ['김철수', '이영희', '박민수', '최지우', '정하늘']
tue = ['이영희', '최지우', '한별', '김철수', '오세훈']

both = []       # 이틀 모두 출석
mon_only = []   # 월요일만 출석
tue_only = []   # 화요일만 출석

for name in mon:        # 이틀출석
    if name in tue:
        both.append(name)

for name in mon:        # 월요일만 출석
    if name not in tue:
        mon_only.append(name)

for name in tue:        # 화요일만 출석
    if name not in mon:
        tue_only.append(name)

print("이틀 모두:", both)
print("월요일만:", mon_only)
print("화요일만:", tue_only)

all_students = []   # 한번이라도 출석 / 중복 X

for name in mon:
    if name not in all_students:
        all_students.append(name)

for name in tue:
    if name not in all_students:
        all_students.append(name)

print("출석한 학생 수:", len(all_students))