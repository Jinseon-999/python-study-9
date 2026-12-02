

# 클래스 : 객체를 만드는 설계도

# 인스턴스 : 클래스 설계도로 부터 생성된 실체
# (인스턴스객체)

# 클래스 이름 대문자로 시작 (CamelCase)
class Person:
    def greeting(self):     # 메소드 : 클래스 안의 속한 함수, 첫매개변수는 self
        print("Hello")

# greeting() 그냥 부르는 함수X -> 해당 클래스로 생성한 인스턴스 객체가 실행하는 함수

# 인스턴스 객체 생성
james = Person()
james.greeting()


maria = Person()
maria.greeting()

print( type(james))
print( type(maria))

print( isinstance(james, Person)) # 이 변수가 Person 이라는 클래스 설계도로 만들어진 인스턴스인가?
print( isinstance(maria, Person))

list1 = [1, 2, 3]
print( isinstance(list1, Person))

# 자료형도 클래스다
list2 = list() # dict()
list2.append(10) # 함수 ? 메소드 ?
print(list2, type(list2), type('abc'))


# 클래스 : 설계도         속성, 기능(동작), 생성자
#                       변수, 함수       함수(처음 생성할때 할일)

class Person2:

    def __init__(self, name, age, address):     # 생성자        객체.__intit__ 호출X    Person2() 생성시점에 자동 호출
        self.name = name
        self.age = age
        self.address = address

    def greeting(self):
        print(f'안녕하세요. {self.name}입니다.')

    def introduce(self):
        print(f'저는 {self.age}살이고, {self.address}에 거주합니다.')

james = Person2('제임스', 30, '중앙동')
maria = Person2('마리아', 25, '남서동')

james.greeting()
james.introduce()


maria.greeting()
maria.introduce()

print(maria.name)
print(maria.age)
print(maria.address)

print(james.name)
james.age = 35

james.introduce()
# 메소드 호출 : 내부에서 호출 self.메소드()

class Account:
    def __init__(self, owner, balance=0): # 계좌소유주, 잔액
        self.owner = owner
        self.balance = balance

    def deposit(self, amount):
        self.balance += amount
        self.show()

    def withdraw(self, amount):
        if amount > self.balance:
            print('잔액이 부족합니다.')
            return
        self.balance -= amount
        self.show()
        
    def show(self):
        print(f'{self.owner} 계좌의 잔액 : {self.balance:,} 원')

acc1 = Account('김사장', 50000)
acc1.show()
acc1.deposit(5000)
acc1.withdraw(90000)
acc1.withdraw(25000)
print(acc1.balance)

acc2 = Account('최사장')    # balance = 0 기본값
acc2.show()


# 비공개 속성 : __속성 (외부에서 접근 불가)
class Wallet:
    def __init__(self, money):
        self.__money = money
        # 비공개 내부 속성 __money

    def pay(self, amount):
        if amount > self.__money:
            print("돈이 부족합니다.")
            return
        
        self.__money -= amount
        print('남은돈 : ', self.__money)

w = Wallet(50000)
w.pay(60000)
w.pay(30000)
# w.__money = 99000     w.__money 내부속성인 __money에    접근X 새로운속성 생성
w.pay(90000)
print(w.__money) #AttributeError: 'Wallet' object has no attribute '__money'