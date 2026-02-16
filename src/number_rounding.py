def round_number(number,decimalcount):
    if(decimalcount == 0):
        return round(number)
    else:
        return round(number, decimalcount)