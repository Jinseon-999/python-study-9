# 파일 입출력

# 파일에 작성하기
# 읽기/쓰기


# open(파일명, 모드, encoding)  utf-8
# 읽기모드 'r' 쓰기모드 'w' 추가이어쓰기 'a'

# 현재 이 파이썬을 실행하는 위치경로가 기준 경로가 됨
file1 = open("hello.txt", 'w', encoding='utf-8')
file1.write("Hello World")
file1.write("Hello Python")
file1.write("Hello file")
file1.close()   # 파일 닫기

file2 = open("hello.txt", 'r', encoding='utf-8')
s2 = file2.read()
print(s2)
file2.close()


# with 문 -> 해당 블록 실행문이 끝나면 자동으로 close 까지 해줌
with open("hello.txt", 'r', encoding='utf-8') as file3:
    print(file3.read())

with open("hello2.txt", 'w', encoding='utf-8') as file4:
    for i in range(5):
        file4.write('Hello World [i] \n')   # \n 줄바꿈

lines = ['헬로\n', '안녕\n', '잘가\n']
with open("hello2.txt", 'w', encoding='utf-8') as file4:
    file4.writelines(lines)

        # append 추가하다 이어쓰기
with open("hello2.txt", 'a', encoding='utf-8') as file4:
    file4.write("이건 a로 추가한 라인\n")


with open("hello2.txt", 'r', encoding='utf-8') as file4:
    line = file4.readline() # 한줄씩 읽어오기
    # print(line)
    while line != '':
        print(line, end="")
        line = file4.readline()

with open("hello2.txt", 'r', encoding='utf-8') as file4:
    for line in file4:      # 한줄씩 읽어오기
        print(line, end="")

with open("hello2.txt", 'r', encoding='utf-8') as file4:
    lines = file4.readlines()
    print(lines)



### csv 확장자 형태 파일로 저장     값,값,값    값|값|값

scores = [['가이름',90, 95], ['나이름',80, 85]]
with open("scores.csv", 'w', encoding='utf-8') as file5:
    file5.write('이름,국어,영어\n')
    for score in scores:
        file5.write(f'{score[0]},{score[1]},{score[2]}\n')

with open("scores.csv", 'r', encoding='utf-8') as file5:
    header = file5.readline()
    for line in file5:
        print( line.split(',') )

# readlines() -> 리스트
# '\n'  replace('\n','')    strip('\n')


# 파이썬 작성한 내용을 파일에 바이너리 형태로 읽기/쓰기
# 'wb' 'rb'

import pickle

data = {'name':'홍길동', 'age':25, 'skills':['python', 'sql']}
with open('data.p', 'wb') as fileb:
    pickle.dump(data, fileb)
    
with open('data.p', 'rb') as fileb:
    load_data = pickle.load(fileb)
    print(load_data)

# 파일 정리
import os
# os.remove("파일명")

# files = ['hello.txt', 'hello2.txt', 'scores.csv', 'data.p']
# for name in file:
#     os.remove(name)