import pandas as pd

df=pd.read_csv('health_data.csv')

# print(df)

print("HealthBot: Hi! I'm a simple bot. Ask me about a symptom or say 'quit'")

# getting inside the loop
while True:
    user_text=input("\nYou:").lower()

    # checks if user need to exit loop
    found_answer=False
    if user_text=='quit':
        print("HealthBot: Goodbye! Stay Healthy")
        break

    # 'Librarian loop'
    for index,row in df.iterrows():
        # Clean Up the key words from the csv
        keywords_list=str(row["Keywords"]).split(",")

        for word in keywords_list:
            # print(word)
            clean_word=word.strip().lower()
            if clean_word in user_text:
                print("HealthBot: ", row['Response'])
                found_answer=True
                break# stop looking at keywords for this row

        if found_answer:
            break# stop looking at any other rows since we found a match
    
    #if no match found
    if not found_answer:
        print("HealthBot: I don't know that one. Try asking about 'fever' or 'diet'")
