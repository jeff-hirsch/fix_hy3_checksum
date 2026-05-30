# Calculates the checksum for a string
# Based on https://groups.google.com/g/sdif-forum/c/60WpYBNa8FE?pli=1
# Step 1.) Excluding the checksum characters sum all of the even (0,
# 2, 4, ...,124, 126) characters, this is sumEvn
# sumEvn = val0 + val2 + ... + val124 + val126

# Step 2.) Excluding the checksum characters sum twice the value all
# of the odd (1, 3, 5, ...,125, 127) characters, this is sumOdd.
# sumOdd = 2*val1 + 2*val2 + ... + 2*val125 + 2*val127

# Step 3.) Add the two sums (even and odd) together
# sum = sumEvn + sumOdd

# Step 4.) Divide by 21 and only take the integer portion (no
# rounding)
# result = (int) sum/21

# Step 5.) Now add 205 to the result
# sum2 = result + 205

# Step 6.) The checksum digits are ones and tens digits from sum2 in
# reverse order
# checksum => sum2(ones digit) sum2(tens digit)

def is_even(number):
    return number % 2 == 0

def hy3_checksum(long_string):
    string_length = len(long_string)
    even_sum = 0
    odd_sum = 0
    for i in range(string_length):
        if is_even(i):
            even_sum = even_sum + ord(long_string[i])
        else:
            odd_sum = odd_sum + 2*ord(long_string[i])
    total_sum = (even_sum + odd_sum)//21 + 205
    return(str(total_sum)[-1] + str(total_sum)[-2])