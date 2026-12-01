# [파이썬 퀴즈13 - 함수]

# 문제1)
# 정수를 받아서 짝수면 True, 홀수면 False 를 반환하는 함수 is_even 을 만드세요.

def is_even(n):
    return n % 2 == 0 # 짝수 = 0.True, 홀수 = 1.False

'''
=
def is_even(n):
    if n % 2 == 0:
        return True
    else:
        return False
'''

# 문제2)
# 리스트를 받아서 (최솟값, 최댓값, 평균) 을 반환하는 함수 get_stats 를 만드세요.
# min, max, sum 함수를 사용하지 않고 반복문으로 구현하세요.

def get_stats(numbers):
    min_val = numbers[0]
    max_val = numbers[0]
    total = 0
    for num in numbers:
        if num < min_val:
            min_val = num
        if num > max_val:
            max_val = num
        total += num
    avg = total / len(numbers)
    return (min_val, max_val, avg)

# 문제3)
# 시간(0~23)을 받아서 식사 구분을 반환하는 함수 get_meal 을 만드세요.
# 6~10시 아침 / 11~14시 점심 / 17~20시 저녁 / 21~23시 야식 / 그 외 금식

def get_meal(hour):
    if 6 <= hour <= 10:
        return "아침"
    elif 11 <= hour <= 14:
        return "점심"
    elif 17<= hour <= 20:
        return "저녁"
    elif 21 <= hour <= 23:
        return "야식"
    else:
        return "금식"


# 문제4)
# 점수를 여러 개 받아서(가변 인수) 평균을 반환하는 함수 average 를 만드세요.
# 키워드 인수 digits 로 소수점 자리수를 지정할 수 있게 하고, 기본값은 1 입니다.
# average(90, 85, 77) → 84.0
# average(90, 85, 77, digits=2) → 84.0

def average(*score, digits=1):
    if len(score) == 0:
        return 0
    avg = sum(score) / len(score)
    return round(avg, digits)

average(90, 85, 77)