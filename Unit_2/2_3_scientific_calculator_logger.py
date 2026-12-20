import math
class NegativeSqrtError(Exception): pass
history=[]
def calculate(op,a,b=None):
    if op=="add": return a+b
    if op=="subtract": return a-b
    if op=="multiply": return a*b
    if op=="divide": return a/b
    if op=="power": return a**b
    if op=="sqrt":
        if a<0: raise NegativeSqrtError("Cannot calculate square root of a negative value.")
        return math.sqrt(a)
    if op=="log": return math.log(a)
    if op=="sin": return math.sin(math.radians(a))
    if op=="cos": return math.cos(math.radians(a))
    if op=="tan": return math.tan(math.radians(a))
    raise ValueError("Unknown operation.")
def main():
    print("Operations: add, subtract, multiply, divide, power, sqrt, log, sin, cos, tan")
    while True:
        op=input("\nOperation (exit to stop): ").lower().strip()
        if op=="exit": break
        try:
            a=float(input("First value: "))
            b=float(input("Second value: ")) if op in {"add","subtract","multiply","divide","power"} else None
            answer=calculate(op,a,b)
        except (ValueError,ZeroDivisionError,OverflowError,NegativeSqrtError) as e:
            print("Calculation error:",e)
        else:
            history.append((op,a,b,answer)); print("Result:",answer)
        finally:
            print("Audit status: calculation attempt completed.")
    print("\nValid calculation history:")
    for item in history: print(item)
if __name__ == "__main__": main()
