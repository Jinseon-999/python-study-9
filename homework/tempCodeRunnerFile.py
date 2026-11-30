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

print(f'{'':6}{"1열":3>}{"2열":3>}{"3열":3>}{"4열":3>}{"5열":3>}')
# 좌석표 출력
for i in range(3):
    print(f'{i + 1}{"행:"}*{seats[i]:4>})

# 남은 좌석 계산
total = 0

for row in seats:
    total += row.count("O")

print("남은 좌석:", total)