operations_count = 0
def fibonacci(n):
    if n <= 0: return []
    if n == 1: return [0]
    values = fibonacci(n-1)
    values.append(values[-1] + (values[-2] if len(values)>1 else 1))
    return values
def factorial(n):
    if n < 0: raise ValueError("Negative factorial is not defined.")
    return 1 if n <= 1 else n*factorial(n-1)
def recursive_sum(values):
    return 0 if not values else values[0]+recursive_sum(values[1:])
def binary_search(values, target, low=0, high=None):
    if high is None: high=len(values)-1
    if low>high: return -1
    mid=(low+high)//2
    if values[mid]==target: return mid
    if target<values[mid]: return binary_search(values,target,low,mid-1)
    return binary_search(values,target,mid+1,high)
def greet(name="Student", message="Welcome"):
    return f"{message}, {name}!"
def scope_demo():
    global operations_count
    operations_count += 1
    local_note = "This is a local variable."
    print(local_note, "| Global operation count:", operations_count)
def main():
    global operations_count
    while True:
        print("\n1 Fibonacci  2 Factorial  3 Recursive sum  4 Binary search")
        print("5 Lambda/filter/map pipeline  6 Arguments and scope  0 Exit")
        choice=input("Choice: ").strip()
        try:
            if choice=="1":
                n=int(input("Terms (0-30): "))
                if not 0<=n<=30: print("Enter 0 to 30."); continue
                print(fibonacci(n))
            elif choice=="2": print("Factorial:",factorial(int(input("Integer: "))))
            elif choice=="3":
                a=list(map(int,input("Integers: ").split())); print("Sum:",recursive_sum(a))
            elif choice=="4":
                a=sorted(map(int,input("Integers: ").split())); t=int(input("Target: "))
                print("Sorted:",a,"Index:",binary_search(a,t))
            elif choice=="5":
                a=list(map(float,input("Numbers: ").split()))
                clean=list(filter(lambda x:x>=0,a))
                print("Non-negative:",clean)
                print("Even whole numbers:",list(filter(lambda x:x%2==0,map(int,clean))))
                print("Squared less 10%:",list(map(lambda x:round(x*x*.9,2),clean)))
            elif choice=="6":
                print(greet()); print(greet(name="Sidhant",message="Hello")); scope_demo()
            elif choice=="0": break
            else: print("Invalid choice."); continue
            operations_count += 1
        except ValueError as e: print("Input error:",e)
if __name__ == "__main__": main()
