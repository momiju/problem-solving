# 길이 N, 합 S
N, S = map(int,input().split())
arr = list(map(int,input().split()))

left=0
total=0
min_length=N+1

for right in range(N):
    total+=arr[right]

    while total>=S:
        if min_length > (right-left+1):
            min_length = (right-left+1)

        total-=arr[left]
        left+=1

if min_length == N+1:
    print(0)
else:
    print(min_length)