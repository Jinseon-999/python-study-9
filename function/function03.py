#재귀함수

# 함수안에서 자기 자신(함수)을 다시 호출하는 구조



# 함수() 함수() 함수() ... 함수() 함수() 끝나는 조건(return 필수)

# 무한루프(호출) 
# def hello():
#     print("Hello")
#     hello()

# hello()

def hello(count):

    if count == 0:
        return
    print("hello ", count)
    count -= 1
    hello(count)

hello(5)


def countdown(n):
    if n == 0:
        print("발사")
        return
    print(n)
    countdown(n-1)

countdown(3)


#팩토리얼   5!    5*4*3*2*1     10! 10*9*.....2*1

#반복문
#재귀함수

def factorial(n):
    if n == 1:
        return 1
    return n * factorial(n-1)

print(factorial(5))

'''
factorial(5)
    5 * factorial(4)
    5 * 4 * factorial(3)
    5 * 4 * 3 * factorial(2)
    5 * 4 * 3 * 2 * factorial(1)
    5 * 4 * 3 * 2 * 1
'''

#반복
def factorial2(n):      # 5 4 3 2 1     1 2 3 4 5 
    result = 1
    for i in range(1, n+1):
        result = result * i

    return result

print( factorial2(5) )


#리스트의 합계 재귀함수
def sum_list(nums): 
    if not nums:    #빈 리스트
        return 0
    return nums[0] + sum_list(nums[1:])

print( sum_list([1,2,3,4,5]) )

'''
sum_list([1,2,3,4,5])
    1 + sum_list([2,3,4,5])
    1 + 2 + sum_list([3,4,5])
    1 + 2 + 3 + sum_list([4,5])
    1 + 2 + 3 + 4 + sum_list([5])
    1 + 2 + 3 + 4 + 5 + sum_list([])
    1 + 2 + 3 + 4 + 5 + 0
'''
def sum_list2(nums): 
    return sum(nums)



# 피보나치 수열 : 0, 1, 1, 2, 3, 5, 8 ...
def fib(n):
    if n < 2:
        return n
    return fib(n-1) + fib(n-2)

print( [ fib(i) for i in range(10)])
'''
    fib(5)
    fib(4) + fib(3)
    fib(3) + fib(2) + fib(2) + fib(1)
                        fib(1) + fib(0)
    

'''

# 회문 판단    재귀함수
def is_palindrome(word):
    if len(word) < 2:
        return True
    if word[0] != word[-1]:     #  level        eve
        return False
    return is_palindrome( word[1:-1] )  # eve       v

print( is_palindrome('level'))
print( is_palindrome('hello'))