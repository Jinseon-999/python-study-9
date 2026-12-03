# 문제1) 두 점 사이의 거리 구하기
# x, y 좌표를 속성으로 가지는 Point2D 클래스를 만들고
# 두 점 사이의 거리를 구하는 메서드 distance(other) 를 만드세요.
# p1 = Point2D(30, 20), p2 = Point2D(60, 50) → 42.42...
# (피타고라스 정리 : sqrt(a² + b²), math.sqrt 사용)

'''
import math

class Point2D:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def distance(self, other):
        # self. x, y 좌표    other 다른점의 x, y 좌표
        a = self.x - other.x
        b = self.y - other.y

        c = math.sqrt(a*a + b*b)     # 루트(a제곱 + b제곱)
        return c  #두 좌표의 거리


p1 = Point2D(30, 20)
p2 = Point2D(60, 50)
# → 42.42...
print(p1.distance(p2))
print(p2.distance(p1))

print(Point2D(2,2).distance(Point2D(5,6)))

'''

# 내 답안
import math

class Point2D:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def distance(self, other):
        a = other.x - self.x
        b = other.y - self.y 
        return math.sqrt( a**2 + b**2 )

p1 = Point2D(30, 20)
p2 = Point2D(60, 50)

print(p1.distance(p2))

# 문제2) 학생 성적 관리
# Student 클래스
# - 속성 : name, scores(딕셔너리 {'국어': 90, ...})
# - 메서드 : total(), average(), grade()  (평균 90 이상 A, 80 이상 B, 70 이상 C, 나머지 F)
# 학생 3명을 만들어 이름, 평균, 학점을 출력하세요.
'''
class Student:
    def __init__(self, name, scores):
        self.name = name
        self.scores = scores

    def total(self):
        #scores 딕셔너리   "국어":90  "수학": 40
        return sum(self.scores.values())

    def average(self):
        # 총합 / 갯수
        return self.total() / len(self.scores)

    def grade(self):
        avg = self.average()
        if avg >= 90:
            return "A"
        elif avg >= 80:
            return "B"
        elif avg >= 70:
            return "C"
        else:
            return "F"

s1 = Student("s1", {"국어":80, "영어":70, "수학": 50 })
s2 = Student("s2", {"국어":88, "영어":41, "수학": 95 })
s3 = Student("s3", {"국어":90, "영어":85, "수학": 100 })

print(s1.name, s1.average(), s1.grade())
print(s2.name, s2.average(), s2.grade())
print(s3.name, s3.average(), s3.grade())
'''

# 내 답안
class Student:
    def __init__(self, name, scores):
        self.name = name
        self.scores = scores

    def total(self):
        total = 0
        for score in self.scores.values():
            total += score
        return total
            
    
    def average(self):
        return self.total() / len(self.scores)

    def grade(self):
        if self.average() >= 90:
            return "A"
        elif self.average() >= 80:
            return "B"
        elif self.average() >= 70:
            return "C"
        else:
            return "F"

    def show(self):
        print(f'{self.name}, {self.average():.0f}, {self.grade()}')

james = Student('제임스', {'국어': 90, '영어': 85, '수학': 95})
maria = Student('마리아', {'국어': 80, '영어': 75, '수학': 85})
dobby = Student('도비', {'국어': 60, '영어': 65, '수학': 70})

james.show()
maria.show()
dobby.show()

# 문제3) 상속
# Animal 클래스 (속성 name, 메서드 speak() → '...')
# Dog, Cat 클래스가 Animal 을 상속받아 speak() 를 오버라이딩 하세요.
# Dog → '멍멍', Cat → '야옹'
# 리스트에 여러 동물을 넣고 반복문으로 '이름: 울음소리' 를 출력하세요.

'''
class Animal:
    def __init__(self, name):
        self.name = name

    def speak(self):
        return "..."

class Dog(Animal):
    def speak(self):
        return "멍멍"

class Cat(Animal):
    def speak(self):
        return "야옹"

a_list = [ Dog("개1"), Cat("야옹1"), Dog("멍2"), Cat("냥3"), Animal("동물5")  ]

for a in a_list:
    print(f'{a.name}: {a.speak()}')
'''

# 내 답안
class Animal:
    def __init__(self, name):
        self.name = name

    def speak(self):
        return '...'
    
    def show(self):
        print(f'{self.name}: {self.speak()}')
    
class Dog(Animal):
    def speak(self):
        return '멍멍'

class Cat(Animal):
    def speak(self):
        return '야옹'

coco = Dog('코코')
choco = Dog('초코')
nabi = Cat('나비')
banco = Cat('반코')

coco.show()
choco.show()
nabi.show()
banco.show()

animals = [
    Dog('코코'),
    Cat('나비'),
    Dog('초코'),
    Cat('반코')
]
for animal in animals:
    print(f'{animal.name}: {animal.speak()}')