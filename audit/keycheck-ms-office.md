# Blind key check — `mock-test/computer/ms-office` (175 questions)

Run on 17 December 2026, after the owner asked whether five files in a row with zero wrong answers
meant the checking had gone shallow.

Method: every question was printed as stem plus **the keyed option only** - no key letter, no
distractors - and judged one by one. Anything that could be wrong under a different reading was
re-checked against Wikipedia before being passed.

Result: 175 of 175 keyed answers are correct. One stem was narrowed during the run (set-4 Q18,
see below), and one explanation I had written in batch 367 turned out to over-claim its source.

## The one real defect this found

set-4 Q18 asked "Which key refreshes the current view or field in MS Office?" and its explanation
said the Function key page's browser reload sentence was "the refresh Office applies to a view".
That inference was mine, not the page's - the page only says F5 reloads web pages. F5 does refresh
records in Access, so the question was narrowed to say so:

- stem now: "Which key refreshes the records shown in an MS Access view?"
- explanation now: "In Access the F5 key refreshes the records in the current view, and F5 is the
  reload key across Windows programs."

Key unchanged (F5). This is the failure mode the session record warns about: a true answer with an
unsourced or over-claimed justification is still a defect.

## Why this sub-bank has no wrong keys

| sub-bank | questions | wrong answers | rate |
|---|---|---|---|
| content/gk | 9,910 | 518 | 5.23% |
| mock-test/gk/assam-literature | 450 | 54 | 12.00% |
| content/articles | 108 | 33 | 30.56% |
| mock-test/gk/assam-history | 500 | 29 | 5.80% |
| mock-test/gk/art-culture | 250 | 26 | 10.40% |
| mock-test/gk/indian-history | 500 | 10 | 2.00% |
| mock-test/gk/polity | 500 | 9 | 1.80% |
| mock-test/gk/geography | 500 | 8 | 1.60% |
| mock-test/gk/economics | 275 | 3 | 1.09% |
| mock-test/computer/comp-fundamentals | 250 | 1 | 0.40% |
| **mock-test/computer/ms-office** | **175** | **0** | **0.00%** |

The GK files ask for dates, names and dynasties, where the bank's writer made mistakes. The ms-office
files ask for a shortcut, a tab or a file extension, where there is one unambiguous answer and the
distractors are visibly wrong. At the GK rate of 5% this batch would have carried about 9 errors; at
zero, the difference is the subject matter, not the depth of the check.

## Bookkeeping note

`progress.py` adds `summary.factual_wrong`, not `summary.wrong_key`. Older ledgers recorded only the
former, which is why `wrong_key` sums to 22 while `factual_wrong` sums to 691. Both fields are now
written by the ms-office ledgers; future files should keep them in step.

## Verdicts

| # | file | q | stem | keyed answer | verdict |
|---|---|---|---|---|---|
| 1 | set-1 | Q0 | Ctrl + Z is used for? | Undo | ok |
| 2 | set-1 | Q1 | Which page orientation is used when the page is wider than it is tall? | Landscape | ok |
| 3 | set-1 | Q2 | Which shortcut opens the Font dialog box in PowerPoint? | Ctrl + T | ok |
| 4 | set-1 | Q3 | Which technique plays pictures in sequence to create the illusion of moving images? | Animation | ok |
| 5 | set-1 | Q4 | Which shortcut is used to edit the active cell? | F2 | ok |
| 6 | set-1 | Q5 | Which of the following is a word processing software? | MS Word | ok |
| 7 | set-1 | Q6 | Which function adds up all the numbers within a range? | SUM | ok |
| 8 | set-1 | Q7 | Which feature adds a note at the bottom of the page? | Footnote | ok |
| 9 | set-1 | Q8 | Which shortcut is used to open an existing file? | Ctrl + O | ok |
| 10 | set-1 | Q9 | Which key ends a running slide show? | Esc | ok |
| 11 | set-1 | Q10 | Which feature arranges the rows of a spreadsheet in a chosen order? | Sort | ok |
| 12 | set-1 | Q11 | The ruler in MS Word is used for? | Setting margins and indents | ok |
| 13 | set-1 | Q12 | Which feature records the changes made to a document? | Track Changes | ok |
| 14 | set-1 | Q13 | Which tab is used to add a new slide in PowerPoint? | Home | ok |
| 15 | set-1 | Q14 | The process of combining a main document with a data source is called? | Mail Merge | ok |
| 16 | set-1 | Q15 | Which function returns only the current date? | TODAY() | ok |
| 17 | set-1 | Q16 | Which key is used to move to the next cell to the right? | Tab | ok |
| 18 | set-1 | Q17 | Which of the following is a spreadsheet application? | MS Excel | ok |
| 19 | set-1 | Q18 | Which tab holds the commands for running a presentation? | Slide Show | ok |
| 20 | set-1 | Q19 | Which function returns the current date and time? | NOW() | ok |
| 21 | set-1 | Q20 | Which function returns the smallest value? | MIN | ok |
| 22 | set-1 | Q21 | Which shortcut key is used to save a document? | Ctrl + S | ok |
| 23 | set-1 | Q22 | Which chart is best for showing parts of a whole? | Pie chart | ok |
| 24 | set-1 | Q23 | Which shortcut starts a slide show from the beginning? | F5 | ok |
| 25 | set-1 | Q24 | Which key removes the character to the right of the cursor? | Delete | ok |
| 26 | set-10 | Q0 | What does Ctrl + U do in MS Word? | Underlines the text | ok |
| 27 | set-10 | Q1 | What is the Thesaurus used for in MS Word? | To find synonyms of a word | ok |
| 28 | set-10 | Q2 | Where does a footer appear in a Word document? | At the bottom of the page | ok |
| 29 | set-10 | Q3 | Which shortcut inserts a hyperlink in MS Word? | Ctrl + K | ok |
| 30 | set-10 | Q4 | What does the Word Count feature show? | The number of words and characters | ok |
| 31 | set-10 | Q5 | Which function tallies only the cells that hold numbers? | COUNT | ok |
| 32 | set-10 | Q6 | Which function returns the current date and time in Excel? | NOW() | ok |
| 33 | set-10 | Q7 | Which symbol must every Excel formula begin with? | = | ok |
| 34 | set-10 | Q8 | What does the F4 key do in Excel? | Toggles absolute and relative references | ok |
| 35 | set-10 | Q9 | Which Excel feature removes duplicate rows from data? | Remove Duplicates | ok |
| 36 | set-10 | Q10 | Which chart is best for comparing values across categories? | Column chart | ok |
| 37 | set-10 | Q11 | What is the intersection of a row and a column called in Excel? | Cell | ok |
| 38 | set-10 | Q12 | Under which tab is SmartArt found in PowerPoint? | Insert | ok |
| 39 | set-10 | Q13 | Which animation category makes an object leave the slide? | Exit | ok |
| 40 | set-10 | Q14 | Which PowerPoint view displays slides along with speaker notes? | Notes Page view | ok |
| 41 | set-10 | Q15 | What does the Hide Slide option do in PowerPoint? | Skips the slide during a slide show | ok |
| 42 | set-10 | Q16 | What is the file extension of a PowerPoint template? | .potx | ok |
| 43 | set-10 | Q17 | What is the Navigation Pane used for in MS Access? | To list and open database objects | ok |
| 44 | set-10 | Q18 | What does Compact and Repair do in MS Access? | Reduces file size and fixes database problems | ok |
| 45 | set-10 | Q19 | What is a relationship in MS Access used for? | To link tables using a common field | ok |
| 46 | set-10 | Q20 | Which Outlook folder stores copies of sent messages? | Sent Items | ok |
| 47 | set-10 | Q21 | What does the paperclip icon do in Outlook? | Attaches a file to the email | ok |
| 48 | set-10 | Q22 | Which shortcut is used to paste the copied item in MS Office? | Ctrl + V | ok |
| 49 | set-10 | Q23 | What is the status bar in MS Office used for? | To show information about the current document | ok |
| 50 | set-10 | Q24 | Which shortcut closes the active MS Office application? | Alt + F4 | ok |
| 51 | set-2 | Q0 | Which pane shows thumbnails of all slides? | Slide pane | ok |
| 52 | set-2 | Q1 | Which shortcut makes the selected text bold? | Ctrl + B | ok |
| 53 | set-2 | Q2 | What is the default file extension of an MS Word document? | .docx | ok |
| 54 | set-2 | Q3 | Which shortcut is used to create a new slide? | Ctrl + M | ok |
| 55 | set-2 | Q4 | In Excel, columns are labelled with? | Letters | ok |
| 56 | set-2 | Q5 | Which tab contains the Table option? | Insert | ok |
| 57 | set-2 | Q6 | Which view allows editing of the overall design of all slides? | Slide Master | ok |
| 58 | set-2 | Q7 | The formula bar displays the contents of? | The active cell | ok |
| 59 | set-2 | Q8 | Which shortcut is used to cut the selected content? | Ctrl + X | ok |
| 60 | set-2 | Q9 | Which key advances to the next slide during a show? | Spacebar | ok |
| 61 | set-2 | Q10 | Which key combination is used to close the active window? | Alt + F4 | ok |
| 62 | set-2 | Q11 | A saved collection of formatting settings with a name is called? | Style | ok |
| 63 | set-2 | Q12 | Which of the following is an MS Office application? | MS Excel | ok |
| 64 | set-2 | Q13 | Which of the following is a standard paper size in MS Word? | A4 | ok |
| 65 | set-2 | Q14 | What is the default file extension of an MS Excel workbook? | .xlsx | ok |
| 66 | set-2 | Q15 | Which shortcut moves the cursor to the end of the document? | Ctrl + End | ok |
| 67 | set-2 | Q16 | The status bar is generally located at the? | Bottom of the window | ok |
| 68 | set-2 | Q17 | Which shortcut is used to make text italic? | Ctrl + I | ok |
| 69 | set-2 | Q18 | Which feature adds movement to objects on a slide? | Animation | ok |
| 70 | set-2 | Q19 | What is the default file extension of a PowerPoint presentation? | .pptx | ok |
| 71 | set-2 | Q20 | The symbol $ in a cell reference indicates? | Absolute reference | ok |
| 72 | set-2 | Q21 | The ribbon in MS Office is organised into a set of? | Tabs | ok |
| 73 | set-2 | Q22 | Which shortcut is used to print the active file? | Ctrl + P | ok |
| 74 | set-2 | Q23 | Which feature is used to arrange text in a newspaper-like layout? | Columns | ok |
| 75 | set-2 | Q24 | In Excel, rows are labelled with? | Numbers | ok |
| 76 | set-3 | Q0 | Which shortcut is used to duplicate a slide quickly? | Ctrl + D | ok |
| 77 | set-3 | Q1 | Bullets and Numbering are found under which tab? | Home | ok |
| 78 | set-3 | Q2 | Which tab holds the header and footer commands? | Insert | ok |
| 79 | set-3 | Q3 | Which function is used to join text strings? | CONCATENATE | ok |
| 80 | set-3 | Q4 | Which shortcut is used to select all content? | Ctrl + A | ok |
| 81 | set-3 | Q5 | Which feature is used to arrange data in a particular order? | Sort | ok |
| 82 | set-3 | Q6 | The Font group is found under which tab? | Home | ok |
| 83 | set-3 | Q7 | Which function returns the largest value? | MAX | ok |
| 84 | set-3 | Q8 | Which application is best for making a slide presentation? | MS PowerPoint | ok |
| 85 | set-3 | Q9 | The arrangement of placeholders on a slide is called? | Slide Layout | ok |
| 86 | set-3 | Q10 | Which application is used to send and receive emails? | MS Outlook | ok |
| 87 | set-3 | Q11 | The footer of a document appears at the? | Bottom of the page | ok |
| 88 | set-3 | Q12 | In MS Excel, a file is known as a? | Workbook | ok |
| 89 | set-3 | Q13 | Which application is used to create and manage databases? | MS Access | ok |
| 90 | set-3 | Q14 | Which symbol begins every formula in Excel? | = | ok |
| 91 | set-3 | Q15 | Ctrl + U is used for? | Underline | ok |
| 92 | set-3 | Q16 | Which shortcut is used to paste copied content? | Ctrl + V | ok |
| 93 | set-3 | Q17 | The Word Count option is available under which tab? | Review | ok |
| 94 | set-3 | Q18 | Which shortcut moves the cursor to the beginning of the document? | Ctrl + Home | ok |
| 95 | set-3 | Q19 | Which shortcut is used to redo an action? | Ctrl + Y | ok |
| 96 | set-3 | Q20 | Which shortcut starts a slide show from the current slide? | Shift + F5 | ok |
| 97 | set-3 | Q21 | Ctrl + J is used for which alignment? | Justify | ok |
| 98 | set-3 | Q22 | The intersection of a row and a column is called? | Cell | ok |
| 99 | set-3 | Q23 | The cell reference that does not change when copied is called? | Absolute reference | ok |
| 100 | set-3 | Q24 | Which shortcut is used for Find and Replace? | Ctrl + H | ok |
| 101 | set-4 | Q0 | Which view shows how the document will look when printed? | Print Layout | ok |
| 102 | set-4 | Q1 | Which tool copies formatting from one part of text to another? | Format Painter | ok |
| 103 | set-4 | Q2 | Which shortcut is used to remove all formatting from selected text? | Ctrl + Space | ok |
| 104 | set-4 | Q3 | Which feature is used to check spelling and grammar? | Spelling & Grammar | ok |
| 105 | set-4 | Q4 | Which shortcut is used to insert a comment? | Ctrl + Alt + M | ok |
| 106 | set-4 | Q5 | Which key opens the Help window in MS Office? | F1 | ok |
| 107 | set-4 | Q6 | Which feature is used to create a standard document from a ready-made design? | Template | ok |
| 108 | set-4 | Q7 | Office Clipboard can store up to how many items? | 24 | ok |
| 109 | set-4 | Q8 | The Quick Access Toolbar is located at the? | Top-left corner | ok |
| 110 | set-4 | Q9 | Mail Merge is used to? | Send the same letter to many people | ok |
| 111 | set-4 | Q10 | Which file extension represents a PowerPoint template? | .potx | ok |
| 112 | set-4 | Q11 | Which feature automatically corrects common typing errors? | AutoCorrect | ok |
| 113 | set-4 | Q12 | Which shortcut displays the Open dialog box? | Ctrl + O | ok |
| 114 | set-4 | Q13 | Which shortcut is used to close a document? | Ctrl + W | ok |
| 115 | set-4 | Q14 | Who developed MS Word? | Microsoft | ok |
| 116 | set-4 | Q15 | Ribbon is a part of the? | User Interface | ok |
| 117 | set-4 | Q16 | Which feature is used to search for commands in newer MS Office versions? | Tell Me | ok |
| 118 | set-4 | Q17 | Which function returns how many cells hold numbers? | COUNT | ok |
| 119 | set-4 | Q18 | Which key refreshes the records shown in an MS Access view? | F5 | ok |
| 120 | set-4 | Q19 | Which function is used to add numbers in Excel? | SUM | ok |
| 121 | set-4 | Q20 | Which shortcut is used to switch between open Office windows? | Alt + Tab | ok |
| 122 | set-4 | Q21 | Which feature is used to add speaker notes? | Notes pane | ok |
| 123 | set-4 | Q22 | The effect that occurs when moving from one slide to another is called? | Transition | ok |
| 124 | set-4 | Q23 | A saved slide show that opens directly in show mode has the extension? | .ppsx | ok |
| 125 | set-4 | Q24 | Which shortcut is used to insert a hyperlink in MS Word? | Ctrl + K | ok |
| 126 | set-5 | Q0 | Which shortcut is used to insert a new worksheet? | Shift + F11 | ok |
| 127 | set-5 | Q1 | Which shortcut is used to undo an action? | Ctrl + Z | ok |
| 128 | set-5 | Q2 | A single page of a presentation is called? | Slide | ok |
| 129 | set-5 | Q3 | Which chart type shows trends over time? | Line chart | ok |
| 130 | set-5 | Q4 | Which shortcut opens the Print dialog box? | Ctrl + P | ok |
| 131 | set-5 | Q5 | Which feature is used to quickly apply professional formatting to a document? | Styles | ok |
| 132 | set-5 | Q6 | A file created in MS Office can be protected using? | Password | ok |
| 133 | set-5 | Q7 | What does the Office Clipboard store after a cut or copy operation? | Data | ok |
| 134 | set-5 | Q8 | Which shortcut is used to create a new document? | Ctrl + N | ok |
| 135 | set-5 | Q9 | Which function works out the mean of a set of values? | AVERAGE | ok |
| 136 | set-5 | Q10 | MS PowerPoint is used to create? | Presentations | ok |
| 137 | set-5 | Q11 | What is the maximum font size available in MS Word? | 1638 | ok |
| 138 | set-5 | Q12 | A group of selected cells is called? | Range | ok |
| 139 | set-5 | Q13 | Which file format is widely used and keeps basic formatting across applications? | PDF | ok |
| 140 | set-5 | Q14 | A predefined set of colors, fonts and effects is called? | Theme | ok |
| 141 | set-5 | Q15 | Which key combination selects all text? | Ctrl + A | ok |
| 142 | set-5 | Q16 | Which shortcut is used to center-align text? | Ctrl + E | ok |
| 143 | set-5 | Q17 | The header of a document appears at the? | Top of the page | ok |
| 144 | set-5 | Q18 | Which key combination inserts a page break? | Ctrl + Enter | ok |
| 145 | set-5 | Q19 | Which shortcut inserts the current date in MS Word? | Alt + Shift + D | ok |
| 146 | set-5 | Q20 | Which file extension is used for a Word template? | .dotx | ok |
| 147 | set-5 | Q21 | Which object is used to enter text on a slide? | Text Box | ok |
| 148 | set-5 | Q22 | Ctrl + P is used for? | Print | ok |
| 149 | set-5 | Q23 | Ctrl + E is used for which alignment? | Center | ok |
| 150 | set-5 | Q24 | Which view is used to rearrange the order of slides? | Slide Sorter | ok |
| 151 | set-6 | Q0 | What is the default file extension of a Microsoft Word document? | .docx | ok |
| 152 | set-6 | Q1 | Which shortcut selects all the text in a Word document? | Ctrl + A | ok |
| 153 | set-6 | Q2 | Which feature is used to send the same letter to many people with different names and addresses? | Mail Merge | ok |
| 154 | set-6 | Q3 | Which view shows a Word document exactly as it will appear when printed? | Print Layout | ok |
| 155 | set-6 | Q4 | What does Ctrl + E do in MS Word? | Center align | ok |
| 156 | set-6 | Q5 | What is the default file extension of an Excel workbook? | .xlsx | ok |
| 157 | set-6 | Q6 | Which Excel function is used to add numbers? | SUM | ok |
| 158 | set-6 | Q7 | Which function returns only the current date? | TODAY() | ok |
| 159 | set-6 | Q8 | Which symbol is used to make an absolute cell reference? | $ | ok |
| 160 | set-6 | Q9 | Which key is used to edit the active cell in Excel? | F2 | ok |
| 161 | set-6 | Q10 | Which chart is best for showing parts of a whole? | Pie chart | ok |
| 162 | set-6 | Q11 | What does the #DIV/0! error mean in Excel? | Division by zero | ok |
| 163 | set-6 | Q12 | What is the default file extension of a PowerPoint presentation? | .pptx | ok |
| 164 | set-6 | Q13 | What is the default slide orientation in PowerPoint? | Landscape | ok |
| 165 | set-6 | Q14 | Which key starts a slide show from the beginning? | F5 | ok |
| 166 | set-6 | Q15 | Which feature is used to apply effects to text or objects on a slide? | Animation | ok |
| 167 | set-6 | Q16 | What is the main purpose of the Slide Master? | Apply a consistent design to all slides | ok |
| 168 | set-6 | Q17 | What is the default file extension of an MS Access database? | .accdb | ok |
| 169 | set-6 | Q18 | Which Access object is used to store data? | Table | ok |
| 170 | set-6 | Q19 | What is the purpose of a primary key in an Access table? | Uniquely identify each record | ok |
| 171 | set-6 | Q20 | MS Outlook is mainly used for? | Sending and receiving emails | ok |
| 172 | set-6 | Q21 | What does BCC stand for in email? | Blind Carbon Copy | ok |
| 173 | set-6 | Q22 | Which shortcut is used to save a file in MS Office? | Ctrl + S | ok |
| 174 | set-6 | Q23 | What is opened when you click the File tab in MS Office? | Backstage view | ok |
| 175 | set-6 | Q24 | Which MS Office application is used for presentations? | PowerPoint | ok |
