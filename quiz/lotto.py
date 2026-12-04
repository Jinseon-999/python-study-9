import random

def make_numbers(count = 6):
    win = random.sample(range(1,46), count)
    
    return sorted(win)

def check(my, win):
    result = set(my) & set(win)

    return len(result) 
