# Basic check of a captured .bin file: length, % ones, distinct byte values, repeated bytes.
data = open('Ring_Bitstream.bin', 'rb').read()
print(len(data))
print("ones %:", sum(bin(b).count('1') for b in data) / (len(data) * 8) * 100)
print("distinct values:", len(set(data)))
print("repeated bytes:", sum(1 for i in range(1, len(data)) if data[i] == data[i-1]))