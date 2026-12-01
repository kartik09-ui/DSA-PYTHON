def Binary_2_Decimal(x:str)->int:
    decimal_number = 0
    power = 0
    index = len(x)-1
    while index>=0:
        num = int(x[index])*(2**power)
        decimal_number+=num
        index-=1
        power+=1
    return decimal_number

d2b = Binary_2_Decimal("10101")
print(d2b)