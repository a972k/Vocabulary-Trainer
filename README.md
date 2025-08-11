Vocab Trainer


ברוכים הבאים ל-Vocab Trainer!

זוהי אפליקציה פשוטה ויעילה המאפשרת לך לתרגל ולבחון את אוצר המילים שלך. בין אם אתה לומד שפה חדשה או רק רוצה לרענן את הזיכרון, האפליקציה הזו כאן בשבילך.

📝 תיאור האפליקציה
האפליקציה מורכבת משלושה מצבי פעולה:

מצב עריכה (Editing Mode): כאן תוכל להוסיף, למחוק, לעדכן ולצפות במילים בקבוצות (יחידות) שונות.

מצב אימון (Training Mode): במצב זה, האפליקציה תציג לך מילים מהיחידות שבחרת ותיתן לך זמן לחשוב על התרגום שלהן לפני שהיא חושפת אותו. כל מילה תופיע עד 7 פעמים כדי להבטיח שתזכור אותה היטב.

מצב מבחן (Testing Mode): במצב זה, האפליקציה תבחן אותך על המילים שבחרת ותציג לך את הציון שלך בסיום המבחן.

👩‍💻 מדריך למשתמש (ללא ידע טכני)
1. הפעלת האפליקציה
פתח את ה־Terminal (מסוף) במחשב שלך.

נווט לתיקייה בה נמצאים קובצי האפליקציה.

הפעל את האפליקציה על ידי הקלדת הפקודה הבאה ולחיצה על Enter:

python main.py

תפריט ראשי יופיע, המציג את האפשרויות הזמינות.

2. מצב עריכה (Editing Mode)
במצב זה תוכל לנהל את אוצר המילים שלך.

בתפריט הראשי, בחר באפשרות "1" והקש Enter.

כעת תוצג לך רשימת פעולות לבחירה:

1. Add new word: הוספת מילה חדשה. תתבקש להזין את שם היחידה (לדוגמה: "unit_1"), את המילה באנגלית ואת התרגום שלה.

2. Delete a word: מחיקת מילה קיימת. תתבקש להזין את שם היחידה ואת המילה שברצונך למחוק.

3. Update a word: עדכון מילה ותרגומה. תתבקש להזין את שם היחידה, את המילה הקיימת, את המילה החדשה ואת התרגום החדש.

4. List words in a unit: הצגת כל המילים ביחידה מסוימת.

5. Return to main menu: חזרה לתפריט הראשי.

3. מצב אימון (Training Mode)
במצב זה תוכל להתאמן על המילים שלך.

בתפריט הראשי, בחר באפשרות "2" והקש Enter.

תתבקש לבחור יחידה מבין היחידות הקיימות.

לאחר מכן, תתבקש לבחור את טווח המילים לתרגול: Full unit (כל המילים ביחידה) או Practice a range (טווח מילים ספציפי).

האפליקציה תציג לך מילים באופן רנדומלי, תמתין 3 שניות ואז תחשוף את התרגום. כך תוכל לתרגל את זכירת התרגום.

4. מצב מבחן (Testing Mode)
במצב זה תוכל לבחון את עצמך.

בתפריט הראשי, בחר באפשרות "3" והקש Enter.

תתבקש לבחור יחידה.

האפליקציה תציג לך כל מילה ותבקש ממך להקליד את התרגום שלה.

בסיום, תקבל סיכום של הציון שלך ורשימה של התשובות השגויות, אם היו כאלה.

5. יציאה מהאפליקציה
כדי לצאת מהאפליקציה, בחר באפשרות "4" בתפריט הראשי והקש Enter.

🛠️ תלות (Dependencies)
האפליקציה כתובה בשפת Python ודורשת את הספריות הבאות, אותן ניתן להתקין באמצעות pip:

                                                                                                            boto3: נדרש אם אתה משתמש בשמירת קבצים ב-S3 (S3bucket.py).

#Englise

Vocab Trainer
Welcome to Vocab Trainer! This is a simple and effective app that allows you to practice and test your vocabulary. Whether you are learning a new language or just want to refresh your memory, this app is here for you.

📝 App Description
The app consists of three operating modes:

Editing Mode: Here you can add, delete, update and view words in different groups (units).

Training Mode: In this mode, the app will show you words from the units you have selected and give you time to think about their translation before revealing it. Each word will appear up to 7 times to ensure that you remember it well.

Testing Mode: In this mode, the app will test you on the words you have selected and show you your score at the end of the test.

👩‍💻 User Guide (No Technical Knowledge)
1. Launching the App
Open the Terminal on your computer.

Navigate to the folder where the application files are located.

Run the application by typing the following command and pressing Enter:

python main.py

A main menu will appear, showing the available options.

2. Editing Mode
In this mode, you can manage your vocabulary.

In the main menu, select option "1" and press Enter.

You will now be presented with a list of actions to choose from:

1. Add new word: Add a new word. You will be asked to enter the name of the unit (for example: "unit_1"), the English word and its translation.

2. Delete a word: Delete an existing word. You will be asked to enter the name of the unit and the word you want to delete.

3. Update a word: Update a word and its translation. You will be asked to enter the name of the unit, the existing word, the new word and the new translation.

4. List words in a unit: Show all words in a specific unit.

5. Return to main menu: Return to main menu.

3. Training Mode
In this mode you can practice your words.

In the main menu, select option "2" and press Enter.

You will be asked to select a unit from the available units.

Then, you will be asked to select the range of words to practice: Full unit (all words in the unit) or Practice a range (specific word range).

The app will show you words randomly, wait 3 seconds, and then reveal the translation. This way you can practice remembering the translation.

4. Testing Mode
In this mode you can test yourself.

In the main menu, select option "3" and press Enter.

You will be asked to select a unit.

The app will show you each word and ask you to type its translation.

When finished, you will receive a summary of your score and a list of incorrect answers, if any.

5. Exit the application
To exit the application, select option "4" in the main menu and press Enter.

🛠️ Dependencies
The application is written in Python and requires the following libraries, which can be installed using pip:

boto3: Required if you are using S3 file storage (S3bucket.py).
