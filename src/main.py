from Calculator import add, divide,substract
from Matrix import add_matrices

def main():
    print("...")
    print()
    a = add(6,5)
    print("Add: " , a)
    print()
    b = divide(6,5)
    print("divide: " , b)
    print()

    c = substract(60, 50)
    print(".... substraction..." , c)

    print()

    a = [[1, 2, 3],[4, 5, 6]]
    b = [[7, 8, 9],[1, 2, 3]]
    result = add_matrices(a, b)
    for row in result:
        print(row)



if __name__ =="__main__":
    main()