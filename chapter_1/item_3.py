# Item 3: differences between bytes and str 

text = b'hello'  # byte representation

print(list(text))
print(text)


text = 'hello'  # Sequence of Unicode code points
print(list(text))
print(text)
 

def to_str(bytes_or_str):  
    if isinstance(bytes_or_str, bytes):
        value = bytes_or_str.decode('utf-8')
    else:
        value = bytes_or_str
    return value  

    
print(repr(to_str(b'foo')))
print(repr(to_str('bar')))


def to_bytes(bytes_or_str):  
    if isinstance(bytes_or_str, str):
        value = bytes_or_str.encode('utf-8')
    else:
        value = bytes_or_str
    return value  


print(repr(to_bytes(b'foo')))
print(repr(to_bytes('bar')))


# Byte list

byte_list = [1, 2, 3, 4]

for byte in byte_list:
    bits = byte * 8
    combinations = 2**bits
    print(f"Bytes: {byte} | Bits: {bits}  | Combinations: {combinations}")


# Unicode sandwich process 

incoming_data = b'Welcome to Python, Jos\xc3\xa9'

text = to_str(incoming_data)
processed_data = text.upper()
outgoing_data = to_bytes(processed_data) 

print(outgoing_data)

with open('message.bin', 'wb') as file:
    file.write(outgoing_data)

with open('message.bin', 'rb') as file:
    recovered_data = file.read()

recovered_text = to_str(recovered_data)
print(recovered_text)

