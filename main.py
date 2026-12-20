def tail_sum(n,acc=0):
    if n==0:
        return acc
    return tail_sum(n-1,acc+n)
input("tail recursion-last action is recursive call with accumulator. Press Enter.")
print("tail_sum(22):",tail_sum(22))
n=int(input("Enter the number:"))
print("tail_sum(n):",tail_sum(n))
def mirror(n):
    if n==0:
        return 0
    rest=mirror(n-1)
    return rest+2*n
input("Mirror(n) recurses first and then perform 2*n steps back. Press Enter.")
print("mirror(3):",mirror(3))
n=int(input("Enter the number:"))
print("mirror(n):",mirror(n))
def fib(n):
    if n<=1:
        return n
    return fib(n-1)+fib(n-2)
input("fib(n) recurses two times at each step. Press Enter.")
print("fib(3):",fib(3))
n=int(input("Enter the number:"))
print("fib(n):",fib(n))