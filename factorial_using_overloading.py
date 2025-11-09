class Factorial:
    def fact(self, n=None):
        if n is None:
            return "No number given"
        else:
            result = 1
            for i in range(1, n + 1):
                result *= i
            return result
        
m = Factorial()

print("Factorial of 5:", m.fact(5))
print("Factorial of 7:", m.fact(7))
print("No argument:", m.fact())