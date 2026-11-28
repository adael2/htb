import pymem, pymem.memory
import pymem.ressources.structure as struct
import ctypes

# Connect to the target process
pm = pymem.Pymem("HackTheBox CubeMadness1.exe")

def read_memory(value):
    results = []
    address = 0
    # Define the MEMORY_BASIC_INFORMATION structure
    mbi = struct.MEMORY_BASIC_INFORMATION()
    # Convert the integer value to bytes for searching
    pattern = value.to_bytes(4, byteorder='little')
    
    # Iterate through the memory regions of the process
    while ctypes.windll.kernel32.VirtualQueryEx(pm.process_handle, ctypes.c_void_p(address), ctypes.byref(mbi), ctypes.sizeof(mbi)):
        # Check if the memory region is committed and has read/write permissions
        if mbi.State == 0x1000 and mbi.Protect == 0x04:  # MEM_COMMIT and PAGE_READWRITE
            try:
                # Read the memory region into a buffer
                buffer = pm.read_bytes(mbi.BaseAddress, mbi.RegionSize)
                # Search for the pattern in the buffer
                offset = buffer.find(pattern)
                # If found, calculate the actual address and store it
                while offset != -1:
                    # Calculate the actual address of the found pattern
                    results.append(mbi.BaseAddress + offset)
                    # Continue searching for the next occurrence of the pattern
                    offset = buffer.find(pattern, offset + 4)
            except pymem.exception.MemoryReadError:
                pass
        # Move to the next memory region
        address += mbi.RegionSize
    return results

v1 = int(input("Enter the first value to search for: "))
candidates = read_memory(v1)
print(f"Found {len(candidates)} candidates for value {v1}:")

v2 = int(input("Enter the second value to search for: "))
exact_candidates = []

# Check each candidate address to see if it matches the second value
for candidate in candidates:
    try:
        # Read the current value at the candidate address
        current_value = pm.read_int(candidate)
        # Compare it with the second value
        if current_value == v2:
            # If it matches, add it to the list of exact candidates
            exact_candidates.append(candidate)
    except pymem.exception.MemoryReadError:
        pass

print(f"Found {len(exact_candidates)} exact candidates for value {v2}:")

# Modify the exact candidates to a new value (e.g., 20)
for candidate in exact_candidates:
    try:
        pm.write_int(candidate, 20)
        print(f"Modified value at address {hex(candidate)} to 20.")
    except pymem.exception.MemoryWriteError:
        print(f"Failed to modify value at address {hex(candidate)}.")

print("Memory modification complete.")