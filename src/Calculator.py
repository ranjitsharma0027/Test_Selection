def add(a, b):
    print(".... Adding two numbers ...")
    return a+b

def divide(a, b):
    print(" .... Deviding two numbers ...")
    if b ==0:
        raise ValueError("Can not devide by Zero")
    return a/b

def substract(a, b):
    print(".... substracting two numbers ...")
    return a-b
    
