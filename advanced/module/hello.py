

print('hello.py 모듈입니다.')
print('hello.py __name__', __name__)

def add(a,b):
    return a+b

# hello.py 파일을 직접 실행했을때만 작동
if __name__ =='__main__':
    print('hello.py 직접 실행')
    print(add(10, 20))