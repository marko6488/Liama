print("--------------------")
print("")
print("Welkom in PCalc")

num1 = int(input("enter num 1"))
num2 = int(input("enter num 2"))
operator = input("enter operator (+, -) (/ is voor delen en * is voor maal)")

if operator == "+" :
  Out = num1 + num2
  print(Out)
elif operator == "-" :
  Out = num1 - num2
  print(Out)
elif operator == "/" :
  Out = num1 / num2
  print(Out)
else :
  Out = num1 * num2
  print(Out)

print("--------------------")
print("")
print("ver 1.3")
print("Made by Marko/marko6488")
input("\nPress enter to close")
