import random

# Pure original words bina kisi reduction ke
german_words = {
    "ich": "I",
    "du": "you (informal)",
    "er": "he",
    "sie": "she",
    "es": "it",
    "wir": "we",
    "ihr": "you (plural)",
    "Sie": "you (formal)",
    "dies": "this",
    "das": "that",
    "hier": "here",
    "dort": "there",
    "wo": "where",
    "was": "what",
    "wer": "who",
    "wann": "when",
    "warum": "why",
    "wie": "how",
    "ja": "yes",
    "nein": "no",
    "bitte": "please / you're welcome",
    "danke": "thank you",
    "entschuldigung": "excuse me / sorry",
    "hallo": "hello",
    "guten morgen": "good morning",
    "guten abend": "good evening",
    "auf wiedersehen": "goodbye",
    "freund": "friend",
    "familie": "family",
    "haus": "house",
    "schule": "school",
    "lehrer": "teacher",
    "schüler": "student",
    "arbeit": "work",
    "firma": "company",
    "buch": "book",
    "wasser": "water",
    "essen": "food / to eat",
    "reis": "rice",
    "tee": "tea",
    "kaffee": "coffee",
    "katze": "cat",
    "hund": "dog",
    "auto": "car",
    "zug": "train",
    "bahnhof": "station",
    "straße": "street",
    "laden": "shop",
    "krankenhaus": "hospital",
    "zeit": "time",
    "heute": "today",
    "morgen": "tomorrow",
    "gestern": "yesterday",
    "mittag": "noon",
    "nacht": "night",
    "jetzt": "now",
    "vor": "before / in front of",
    "nach": "after",
    "oben": "up / above",
    "unten": "down / below",
    "innen": "inside",
    "außen": "outside",
    "rechts": "right",
    "links": "left",
    "groß": "big",
    "klein": "small",
    "neu": "new",
    "alt": "old",
    "gut": "good",
    "schlecht": "bad",
    "teuer": "expensive",
    "billig": "cheap",
    "viel": "many / much",
    "wenig": "few / little",
    "früh": "early",
    "spät": "late",
    "heiß": "hot",
    "kalt": "cold",
    "mögen": "to like",
    "hassen": "to hate",
    "trinken": "to drink",
    "gehen": "to go",
    "kommen": "to come",
    "sehen": "to see",
    "hören": "to hear",
    "sprechen": "to speak",
    "lesen": "to read",
    "schreiben": "to write",
    "kaufen": "to buy",
    "verkaufen": "to sell",
    "machen": "to do / make",
    "sein": "to be",
    "haben": "to have",
    "wissen": "to know (fact)",
    "verstehen": "to understand",
    "denken": "to think",
    "bauen": "to build",
    "benutzen": "to use",
    "öffnen": "to open",
    "schließen": "to close",
    "stehen": "to stand",
    "sitzen": "to sit",
    "schlafen": "to sleep",
    "aufwachen": "to wake up",
    "zurückkehren": "to return",
}

print("====== WELCOME TO LANGUAGE LEARNING QUIZ ======\n")

# Main Menu Loop
while True:
    print("====================================")
    print("1. German to English Quiz")
    print("2. English to German Quiz")
    print("3. Exit Program")
    print("====================================")
    
    choice = input("Enter your choice (1/2/3): ").strip()
    
    if choice == "1":
        print("\n--- Starting German to English Quiz ---")
        
        # Word list ko shuffle kiya
        word_list = list(german_words.keys())
        random.shuffle(word_list)
        
        score = 0
        total = len(word_list)
        
        for g_word in word_list:
            print(f"\nWhat is the English translation of '{g_word}'?")
            user_ans = input("Your Answer: ").strip().lower()
            
            correct_ans = german_words[g_word].lower()
            meanings = correct_ans.split("/")
            
            is_correct = False
            for m in meanings:
                if user_ans == m.strip():
                    is_correct = True
            
            if is_correct:
                print("Correct!")
                score = score + 1
            else:
                print(f"Wrong! The correct answer was: {german_words[g_word]}")
                
        print(f"\n>>> QUIZ COMPLETED! Your Score: {score}/{total}\n")
        
    elif choice == "2":
        print("\n--- Starting English to German Quiz ---")
        
        # English to German ke liye key-value pairs ko shuffle kiya
        items_list = list(german_words.items())
        random.shuffle(items_list)
        
        score = 0
        total = len(items_list)
        
        for g_word, e_word in items_list:
            print(f"\nWhat is the German translation of '{e_word}'?")
            user_ans = input("Your Answer: ").strip().lower()
            
            correct_ans = g_word.lower()
            
            if user_ans == correct_ans:
                print("Correct!")
                score = score + 1
            else:
                print(f"Wrong! The correct answer was: {g_word}")
                
        print(f"\n>>> QUIZ COMPLETED! Your Score: {score}/{total}\n")
        
    elif choice == "3":
        print("\nThank you for using the Language Learning Quiz. Goodbye!")
        break
        
    else:
        print("\nInvalid Choice! Please enter 1, 2, or 3.\n")