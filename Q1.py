import pandas as pd
s=pd.Series(['10','20','abc',30])
numeric_s=pd.to_numeric(s,errors='coerce')
print(numeric_s)

# note:
# errors='coerse'
# if conversion is possible--> converts normally
# if conversion fails --> replace with NaN