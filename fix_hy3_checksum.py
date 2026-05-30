
import sys
import os
from checksum import hy3_checksum

if len(sys.argv) > 1:
    directory, input_file_name = os.path.split(sys.argv[1])
    base_name, extension = os.path.splitext(input_file_name)

else:
    print("No arguments provided.")
    print("Please use the following format:")
    print("python fix_hy3_checksum.py meet_entries_original_file.hy3")

read_file_name = str(base_name + extension)
print("Reading from file: " + str(read_file_name))
output_file_name = str(base_name + "_modified" + extension)
print("Writing to file: " + str(output_file_name))

line_counter = 1
with open(read_file_name,"r") as read_file:
    with open (output_file_name, "w") as write_file:
        for item in read_file:
            item = item.rstrip()
            calc_checksum = hy3_checksum(item[:-2])
            # Generate the new string
            write_line = item[:-2] + calc_checksum + "\n"
            write_file.write(write_line)        
write_file.close



