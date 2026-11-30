# 문제1) 회문 판별
# 단어를 입력 받아서 회문(거꾸로 읽어도 같은 단어)인지 True / False 로 출력하세요.
# 예) level → True, hello → False
# - 방법1 : 반복문으로 앞뒤 글자 비교
# - 방법2 : 슬라이스로 뒤집어서 비교


# +옵션) 문장 회문 : 공백과 대소문자를 무시하고 판별
# 예) 'Was it a car or a cat I saw' → True

#inp = input("단어 입력: ")
inp = 'Was it a car or a cat I saw'
# 입력받은 단어가 화문이려면? - 공백 / 대소문자 제거
inp2 = inp.lower().replace(" ", "")
#print(inp2)
result = True
# 공백/대소문자 제거한 길이의 /2 
for i in range(len(inp2)//2):
    #앞에서 뒤로 != 뒤에서 앞으로비교
    if inp2[i] != inp2[-(i+1)]:
        result = False # 결과는 False
        break
print(result)

# 슬라이스로 뒤집어서 비교해보기
result = False
for i in range(len(inp2)//2):
    result = inp2 == inp2[::-1]
    
print(result)