# Problem: চারটি সংখ্যার যোগফল এবং ঐ সংখ্যাগুলোর মধ্যে তিনটি সংখ্যা দেয়া হবে, হারানো সংখ্যাটি বের করো।

sum = int(input())
a, b, c = map(int, input().split())

missing_number = sum - (a + b + c)
print(missing_number)
