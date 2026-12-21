# Problem: $N$ টি নাম্বার দেয়া হবে, এর মধ্যে সর্বোচ্চ নাম্বারের মান বের করো এবং তা প্রিন্ট করো।

N = int(input())
A = list(map(int, input().split()))

print(max(A[:N]))
