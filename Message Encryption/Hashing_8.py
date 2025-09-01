def encrypt_message(input_string):
    """
    Encrypted message based on predefined mappings, skipping strings with invalid characters
    but processing and outputting valid strings.

Time Complexity:
    - O(n) where n is the length of input_string. Each character or character sequence is processed once.


    Args:
        input_string (str): The encrypted message to be Encrypted.

    Returns:
        tuple: A tuple containing a boolean indicating whether the encryption was successful
        and the Encrypted message or a message indicating invalid input.
    """
    # Initial mapping creation is O(1) as it's a static operation with a finite  set
    encryption_map = {str(i): chr(96 + i) for i in range(1, 10)}
    encryption_map.update({str(i) + '#': chr(96 + i) for i in range(10, 27)})

    encrypted_message = ""
    i = 0
    # Main encryption loop; Linear time complexity O(n) with respect to the length of input_string
    while i < len(input_string):
        if i + 2 < len(input_string) and input_string[i + 2] == '#':

            sequence = input_string[i:i + 3]
            if sequence not in encryption_map:  # O(1) lookup in a hash map
                return (False, "Invalid input(s) found during encryption.")
            encrypted_message += encryption_map[sequence]  # O(1) for string concatenation in Python
            i += 3
        else:

            char = input_string[i]
            if char not in encryption_map:  # O(1) lookup in a hash map
                return (False, "Invalid input(s) found during encryption.")
            encrypted_message += encryption_map[char]  # O(1) for string concatenation in Python
            i += 1

    return (True, encrypted_message)


def find_input_string(line):
    """
    Extracts the encrypted string from a line of text formatted as 's = "encrypted_string"',
    considering strings with extra quotes or invalid characters as invalid.

    Time Complexity:
        - The overall complexity is O(m) where m is the length of the line,
          primarily due to the need to scan the line to validate the format and characters.

    Args:
        line (str): A line of text containing the encrypted message.

    Returns:
        str or None: The encrypted message if found and valid, otherwise None.
    """
    # Look for the starting pattern 's = "', we are making this assumption based on the format mentioned in the
    # Assignment document, better approach is to use regular expression to handle but since we are not allowed to use
    # external libraries, we are strictly following the input format.

    start_pattern = 's = "'
    valid_chars = "0123456789#"

    # Find the start index of the pattern
    start_index = line.find(start_pattern)
    if start_index == -1:
        # Start pattern not found, return None
        return None

    # Adjust to the start of the actual encrypted message
    start_index += len(start_pattern)

    # Now, we find the last quote in the line, which should mark the end of the encrypted message
    end_index = line.rfind('"')
    if end_index <= start_index:
        # If the end quote is not found or in the wrong place, consider it invalid
        return None

    # Extract the potential encrypted message
    potential_encrypted_message = line[start_index:end_index]

    # Check the potential encrypted message for any invalid characters
    if any(char not in valid_chars for char in potential_encrypted_message):
        # Found invalid characters, consider as invalid input
        return None

    # If we reach this point, the message is considered valid
    return potential_encrypted_message


# File reading and line processing; Assuming k lines with average length m:
# The overall time complexity for processing the input file is O(k * m), where k is the number of lines
# and m is the average length of these lines. This accounts for reading the file and extracting
# and encrypting each line.


try:
    with open('inputPS02.txt', 'r') as file:
        incoming_messages = file.readlines()  # O(k*m)
except FileNotFoundError:
    print("Error: 'inputPS02.txt' file not found.")
    exit()

if not incoming_messages:
    print("Error: The input file is empty.")
    exit()

try:
    with open('outputPS02.txt', 'w') as file:
        for line in incoming_messages:  # O(k)
            validated_string = find_input_string(line)  # O(m) per line
            if validated_string:
                is_valid, result = encrypt_message(validated_string)  # O(m) per line
                if is_valid:
                    # Format the output with "Output: " prefix and enclose the result in quotes
                    formatted_output = f'Output: "{result}"\n'  # O(1)
                    file.write(formatted_output)  # Writing operation; generally O(1) per line
                else:
                    # If the string is invalid, print the error message without writing to the file
                    print(result)  # This prints the error message for invalid inputs
            else:
                # If no valid encrypted string is found in a line, notify the user
                print("No valid encrypted string found:", line)
except Exception as e:
    print(f"An error occurred during processing: {e}")
    exit()

print("Encryption completed successfully and output saved to 'outputPS02.txt'.")

