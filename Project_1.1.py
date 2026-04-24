from deep_translator import GoogleTranslator
from datetime import datetime

# --- CONFIGURATION & DATABASE ---
# Get current date for the filename and entry metadata
current_date = datetime.now().strftime("%B %d, %Y")
vocab_list = []

def add_vocab():
    ''' Function to handle user input and translation logic '''
    while True:
        word = input('Enter new vocabulary: ')

        # Exit condition for the loop
        if word.lower() == 'done':
            break

        # Validation to ensure input is a non-empty string
        if isinstance(word, str) and word.strip() != '':
            # Translate from English to Indonesian using Google API
            translated_word = GoogleTranslator(source='en', target='id').translate(word)

            # Wrap data into a dictionary for organized storage
            entry = {'english' : word.capitalize(),
                     'indonesia' : translated_word.capitalize()}
            
            # Save the entry to our temporary list
            vocab_list.append(entry)
            print(f'Added: {word.capitalize()} = {translated_word.capitalize()}')

# --- EXECUTION ---
add_vocab()

# --- FILE EXPORT ---
# Create a unique filename based on today's date
file_path = f'Study_{current_date}.txt'


with open(file_path, 'w') as file:
    # Iterate through our collection and write each pair to the file
    for item in vocab_list:
        file.write(f'{item['english']} : {item['indonesia']} \n')

# Final confirmation message
print(f'txt file {file_path} was created')
