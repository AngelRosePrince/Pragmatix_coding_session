
n=int(input("Enter:"))

hun=n//100
n=(n%100)

fif=n//50
n=(n%50)

twen=n//20
n=(n%20)

ten=n//10
n=n%10

five=n//5
n=n%5

two=n//2
n=n%2

one=n//1
print(hun+fif+twen+ten+five+two+one)

