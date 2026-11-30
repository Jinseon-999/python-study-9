
# set 세트 : 중복 없는 값 집합, 순서 없음

fruits = {'strawberry', 'grape', 'orange', 'pineapple', 'cherry', 'orange'}
#{value, value}
print(fruits)
print(type(fruits))     # <class 'set'>

# print(fruits[0])        # TypeError: 'set' object is not subscriptable
# 인덱스없음(순서 없음)
print('orange' in fruits)

# set 만들기
a = set("apple")
print(a)
b = set(range(5))
print(b)
c = set()
print(c)
print(type([]))     # list
print(type({}))     # dict

nums = [1,2,2,2,2,2,3,3,3,3,3,4,5,6,7,7,8]
print( set(nums) )
print( list(set(nums)) )
print( len(set(nums)) )

# 집합 연산
a = {1,2,3,4}
b = {3,4,5,6}
print( a | b ) # 합칩합
print( a & b ) # 교칩합
print( a - b ) # 차칩합
print( b - a ) # 차칩합
print( a ^ b ) # 대칭차칩합 (한쪽에만 있는 것)

# 부분집합
print( {1,2} <= a ) # 일부에 포함되어있는가 (부분집합)
print( a >= {3,4} )
print( {5,6}.isdisjoint(a) )    # 겹치는게 없는지 -> 없으면 True
print( {5,6}.isdisjoint(b) )

# set 조작
a = {1, 2, 3}
a.add(4)
a.add(5)
print(a)
a.remove(3)
a.discard(4)
print(a)
# a.remove(20)  # KeyError : 20
a.discard(10)   # 없어도 에러 X
print(a)
# a.update(7) # TypeError: 'int' object is not iterable
a.update({7})
print(a)
a.update({8,9})
print(a)

for i in a:   # 세트에 포함된 값  index:x
    print(i)

# 표현식
print( { i for i in 'apple' if i not in 'al'} ) # a p p l e

class_a = {'김씨', '이씨', '박씨', '최씨'}
class_a = {'이씨', '최씨', '정씨'}
# a와 b과목 모두  들은 사람은?
print( class_a_ & class_b)
# a반만 들은 사람은?
print( class_a_ - class_b)