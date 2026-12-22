# Reads bytes from the Arduino over serial and saves them to a .bin file.
# Change the COM port and output file name as needed.
import serial

ser = serial.Serial('COM3', 115200)
total = 125000

with open('Ring_Bitstream.bin', 'wb') as f:
    for i in range(total):
        f.write(ser.read(1))
        f.flush()
        if (i + 1) % 1000 == 0:
            print(i + 1, "/", total)

ser.close()