import csv
import sys

def process_logic_operations(input_file):

  results = []
  
  # Open input.csv
  with open(input_file, mode='r') as infile:
    csvreader = csv.reader(infile)
    next(csvreader)

    # Read input from input.csv
    for row in csvreader:
        input1 = int(row[0])
        input2 = int(row[1])
        input3 = int(row[2])
        input4 = int(row[3])

        and_output1 = input1 & input2 # First AND operation
        and_output2 = input3 & input4 # Second AND operation

        final_output = and_output1 | and_output2 # Final OR operation

        results.append(str(final_output))
    
    return ''.join(results)
  
def process_output(output):

    bytes_data = bytes(int(output[i:i+8], 2) for i in range(0, len(output), 8))
    text = bytes_data.decode("utf-8")

    return text

input_file = sys.argv[1]
print(f"Processing logic operations from {input_file}...")
output = process_logic_operations(input_file)
processed_output = process_output(output)

print(processed_output)