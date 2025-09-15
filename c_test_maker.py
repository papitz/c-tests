import math
import sys
# %%

# Replaces the second half of a string with underscores
def replace_half_with_underscore(text):
    text_has_newline = '\n' in text
    mid = math.ceil(len(text) / 2)
    if text_has_newline:
        mid -= 1  # Adjust for newline character
        return text[:mid] + '_' * (len(text) - mid - 1) + '\n'
    else:
        return text[:mid] + '_' * (len(text) - mid)

# %%

def compute_c_test(input_text_array):
    new_text_ary = []

    for i in range(len(input_text_ary)):
        if i % 2 == 0:
            replaced = input_text_ary[i]
        else:
            replaced = replace_half_with_underscore(input_text_ary[i])
        new_text_ary.append(replaced)

    return new_text_ary

def get_replaced_words(input_text_array):
    count = 0
    replaced_words_ary = []

    for i in range(len(input_text_ary)):
        if i % 2 == 0:
            continue
        else:
            replaced_words_ary.append(input_text_ary[i])
            count += 1
    
    replaced_words_ary.append(str(count))

    return replaced_words_ary
# %%

def read_file(file_path):
    word_array = []
    try:
        with open(file_path, 'r') as file:
            for line in file:
                words_in_line = line.split()

                if words_in_line:
                    if line.endswith('\n'):
                        last_word = words_in_line[-1] + '\n'
                        words_in_line[-1] = last_word
                
                word_array.extend(words_in_line)
                
    except FileNotFoundError:
        print(f"Error: The file '{file_path}' was not found.")
        return []
    
    return word_array
# %%

def write_to_file(file_path, word_array):
    try:
        with open(file_path, 'w') as file:
            for word in word_array:
                if "\n" in word:
                    file.write(word)
                else:
                    file.write(word + ' ')
    except Exception as e:
        print(f"Error writing to file: {e}")
    
# %%

if __name__ == "__main__":
    if len(sys.argv) > 1:
        input_file = sys.argv[1]
        output_file = "c_test_" + input_file
        input_text_ary = read_file(input_file)
        c_test_text = compute_c_test(input_text_ary)
        replaced_words = get_replaced_words(input_text_ary)
        write_to_file(output_file, c_test_text + ['\n'] + replaced_words)

    else:
        print("Please provide the input file path as a command-line argument.")
