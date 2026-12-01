def Decimal_2_Binary(num:int) -> str:
    res=""
    while num>0:
        if num%2==1:
            res+="1"
        else:
            res+="0"
        num = num//2
    res = res[::-1]   
    return res
d2b = Decimal_2_Binary(21)
print(d2b)
