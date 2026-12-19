import sys 

if sys.version_info < (3, 10):
    print("--Incompatible system--")
else:
    print("--System compatible--")

print(sys.version_info)
print(sys.version)
print(sys.implementation.name)   