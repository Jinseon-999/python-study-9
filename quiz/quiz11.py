# 문제1)
# 영어 문장을 입력 받아서 각 알파벳이 몇 번 나오는지 딕셔너리로 세고
# 많이 나온 순서대로 상위 3개를 출력하세요. (공백, 문장부호 제외 / 소문자로 통일)

# 테스트 문장
# Better late than never, but never late is better.

# 출력 예) e 10, t 8, r 4

eng = 'Better late than never, but never late is better.' #input("영어 문장 입력: ")

eng2 = eng.lower().replace(' ', '').replace(',', '').replace('.', '')
#print(eng2)
counter = {}
for word in eng2:
    if word in counter:
        counter[word] += 1
    else:
        counter[word] = 1
# 각 알파벳 몇번?
print(counter)
# 내림차순으로 정렬
sorted_counter = sorted(counter.items(), key=lambda x: x[1], reverse=True)
# 3개만 뽑기
for word, count in sorted_counter[:3]:
    print(word, count)


# 문제2)
maria = {'korean': 94, 'english': 91, 'mathematics': 89, 'science': 83}
# - 평균 점수를 출력하세요.
# - 90점 이상인 과목만 딕셔너리 표현식으로 만들어 출력하세요.

'''
print( sum(maria.values()) / len(maria) )
'''
total = 0

for sub, score in maria.items():
    total += score

avg = total/len(maria)
print("평균: ", avg)

high_score = {
    sub : score
    for sub, score in maria.items()
    if score >= 90
}

print("90점 이상:", high_score)



# 문제3)
# 두 사람의 관심사를 각각 콤마로 입력 받아서
# - 공통 관심사
# - 전체 관심사(중복 없이, 가나다 순 정렬)
# 를 출력하세요.

# 1번사람취미 : 등산, 사진, 등산, 캠핑
# 2번사람취미 : 캠핑, 낚시, 사진, 캠핑


user1 = '등산, 사진, 등산, 캠핑'
user2 = '캠핑, 낚시, 사진, 캠핑'

hobby1 = set(user1.replace(' ', '').split(','))
hobby2 = set(user2.replace(' ', '').split(','))

# 공통 관심사
common = hobby1 & hobby2

# 전체 관심사
all_hobby = hobby1 | hobby2


print("공통 관심사:", common)
print("전체 관심사:", sorted(all_hobby))


# 문제4)
# 간단한 영단어장
words = {'apple': '사과', 'banana': '바나나', 'cherry': '체리'}
# 영단어를 입력하면 뜻을 출력하고, 없는 단어면 뜻을 입력 받아 단어장에 추가하세요.
# 'q' 입력 시 종료하고 전체 단어장을 출력합니다.

# apple -> 사과
# banana -> 뜻 입력해라 -> 키위 -> 저장
# cherry -> 체리

while True:
    inp = input("영단어 입력: ")

    if inp == 'q':
        print(words)
        break

    if inp in words:   # 입력한 값이 words 키에 있느냐
        print(words[inp])
    else:
        value = input("해당 단어의 뜻을 입력 : ")
        # key 값이 inp 이 단어의 뜻이 value
        # inp:value
        words[inp] = value
    # 없으면 뜻 까지 입력 더 받아서 추가
