import re


pattern = r'^(?:1|0(?:0|10)*11)*(?:0(?:0|10)*|)$'
regex = re.compile(pattern)

test_strings = [
    "",         
    "00",        
    "11",  
    "1010011",  
    "000", 
    "001",     
    "1001",    
    "000001",    
    "00001",  
        
]

print("Validación de cadenas para ER = (1 + 0(0 + 10)*11)*(0(0 + 10)* + λ)\n")
for s in test_strings:
    if regex.fullmatch(s):
        print(f"✅ '{s}' → ACEPTADA")
    else:
        print(f"❌ '{s}' → RECHAZADA")
