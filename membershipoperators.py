marksone=int(input())
markstwo=int(input())
marksthree=int(input())
totalmarks=marksone+markstwo+marksthree
avg=totalmarks/3
valid=range(0,101)
if avg not in valid:
    print('invalid input')
elif avg in range(91,101):
    print("gradea1")
elif avg in range(81,91):
    print('grade a2')
    