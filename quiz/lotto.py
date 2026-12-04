'''


# - make_numbers(count=6) : 1~45 중 중복 없는 번호를 정렬해서 반환

#make_numbers(5)
#make_numbers()

import random

def make_numbers(count=6):
    # 1 ~ 45 중에 랜덤 
    #random.randint(1, 45)  #1~45 랜덤 1개 뽑기
    # result = []
    # for i in range(6):
    #     n = random.randint(1, 45)
    #     if n not in result:
    #         result.append( n )
    # while True:
    #     n = random.randint(1, 45)
    #     if n not in result:
    #         result.append( n )
    #     if len(result) == 6:
    #         break

    # return sorted(result)

    return sorted(random.sample(range(1,46), 6))   #1~45 수중에 6개 뽑기



# print(make_numbers())
# print(make_numbers())
# print(make_numbers())
# print(make_numbers())

# - check(my, win) : 맞은 개수 반환

# my = [2, 11, 12, 33, 35, 38]
# win = [10, 11, 26, 33, 37, 43]
def check(my, win):   
    # 당첨번호와 몇개가 맞았느냐

    # 둘이 같이 가지고 있는 겹치는 -> 교집합 몇개 ?
    my = set(my)
    win = set(win)
    result = my & win
    #print(result)
    #print(len(result))  #겹치는 갯수

    return len(result)

    # count = 0
    # for n in my:
    #     if n in win:
    #         count += 1
    # return count

#print(check([2, 11, 12, 33, 35, 38], [10, 11, 26, 33, 37, 43]))
'''

# 내 답안
import random

def make_numbers(count = 6):
    win = random.sample(range(1,46), count)
    
    return sorted(win)

def check(my, win):
    result = set(my) & set(win)

    return len(result) 
