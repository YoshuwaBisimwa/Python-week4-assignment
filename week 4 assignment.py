def modify_content(content):
    lines = content.split('\n')
    modified_lines = []
    
    for i, line in enumerate(lines, 1):
        modified_line = f"{i}: {line.upper()}"
        modified_lines.append(modified_line)
    
    return '\n'.join(modified_lines)

def file_processor():
    try:
        input_filename = input("Enter the filename to read: ")
        
        with open(input_filename, 'r', encoding='utf-8') as file:
            content = file.read()
        
        modified_content = modify_content(content)
        
        output_filename = f"modified_{input_filename}"
    
        with open(output_filename, 'w', encoding='utf-8') as file:
            file.write(modified_content)
        
        print(f"Success! Modified file saved as: {output_filename}")
        
    except FileNotFoundError:
        print(f"Error: The file '{input_filename}' was not found.")
    except PermissionError:
        print(f"Error: Permission denied to read '{input_filename}'.")
    except UnicodeDecodeError:
        print(f"Error: Could not decode the file '{input_filename}'. Try a different encoding.")
    except IsADirectoryError:
        print(f"Error: '{input_filename}' is a directory, not a file.")
    except Exception as e:
        print(f"An unexpected error occurred: {e}")
