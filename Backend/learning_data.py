"""He file kay karta: day-wise learning plan cha data.
Pratyek career sathi 4 modules, ekun 30 days.
Pratyek module madhe: topics (kay shikaycha) aani 3 MCQ test questions.
Topics aani questions website var distat, mhanun te English madhe ahet.
Lecture link aani practice project career_data.py madhun yetat.
Test che correct answers fakt ikde (backend) ahet — frontend la pathavle jat nahit.
"""

# Lahan helper: question banavayla sopa padta.
# q(question, [options], correct_option_number)  # number 0 pasun suru
def q(question, options, correct):
    return {"question": question, "options": options, "correct": correct}


# Days: Module 1 = Day 1-7, Module 2 = Day 8-14,
#       Module 3 = Day 15-21, Module 4 = Day 22-30. Ekun 30 days.
MODULE_DAYS = [(1, 7), (8, 14), (15, 21), (22, 30)]

LEARNING_PLAN = {
    'Full Stack Developer': [
        {
            "topics": ['HTML tags: headings, paragraphs, links, images', 'Forms and buttons', 'CSS: color, font, margin, padding', 'Layouts with Flexbox'],
            "test": [
                q('Which language creates the structure of a web page?', ['CSS', 'HTML', 'SQL'], 1),
                q('Which tag creates a link?', ['<a>', '<link-page>', '<url>'], 0),
                q('Which CSS property changes text color?', ['font-color', 'text-style', 'color'], 2),
            ],
        },
        {
            "topics": ['Variables: let and const', 'if-else and loops', 'Functions and arrays', 'Changing the page on button click (DOM)'],
            "test": [
                q('How do you create a variable that does not change in JavaScript?', ['const', 'var-only', 'fixed'], 0),
                q('How do you find how many items are in an array?', ['array.size', 'array.length', 'array.count()'], 1),
                q('What runs code when a button is clicked?', ['addEventListener', 'onStart', 'clickRun'], 0),
            ],
        },
        {
            "topics": ['What is a component', 'Props: passing data', 'useState: changing data on the page', 'Showing lists with map'],
            "test": [
                q('What is a component in React?', ['A database table', 'A small reusable part of the UI', 'A CSS file'], 1),
                q('What do you use to store data that changes on the page?', ['useState', 'usePage', 'useData'], 0),
                q('How does a parent pass data to a child?', ['Using props', 'Using email', 'Using CSS'], 0),
            ],
        },
        {
            "topics": ['Node.js and Express server', 'API routes: GET and POST', 'SQL: tables, SELECT, INSERT', 'Connecting frontend and backend'],
            "test": [
                q('Which method asks the server for data?', ['POST', 'GET', 'DELETE-only'], 1),
                q('Which SQL command reads data from a database?', ['SELECT', 'READ', 'GETDATA'], 0),
                q('What is an API?', ['A programming language', 'A way for two software programs to talk', 'A database'], 1),
            ],
        },
    ],
    'AI/ML Engineer': [
        {
            "topics": ['Variables and data types', 'if-else and loops', 'Functions and lists', 'Using dictionaries'],
            "test": [
                q('How do you create a list in Python?', ['[1, 2, 3]', '{1; 2; 3}', '(1-2-3)'], 0),
                q('What is the answer of print(2 + 3 * 2)?', ['10', '8', '7'], 1),
                q('Which word sends an answer back from a function?', ['give', 'send', 'return'], 2),
            ],
        },
        {
            "topics": ['What is a NumPy array', 'Pandas DataFrame', 'Reading a CSV file', 'Cleaning data: missing values'],
            "test": [
                q('What does Pandas use to store table-like data?', ['DataFrame', 'DataBox', 'TableList'], 0),
                q('Which function reads a CSV file?', ['pd.open_csv()', 'pd.read_csv()', 'pd.load()'], 1),
                q('How do you see the first 5 rows of a DataFrame?', ['df.top()', 'df.first(5)', 'df.head()'], 2),
            ],
        },
        {
            "topics": ['Mean, median and mode', 'Basic idea of probability', 'Reading graphs', 'What is correlation'],
            "test": [
                q('What is the mean (average) of 2, 4, 6?', ['4', '5', '6'], 0),
                q('Probability values are always between:', ['0 and 100', '0 and 1', '-1 and 1'], 1),
                q('What is the median?', ['The largest value', 'The middle value', 'The total of all values'], 1),
            ],
        },
        {
            "topics": ['What is Machine Learning', 'Training data and test data', 'Building a simple prediction model', 'Checking the model (accuracy)'],
            "test": [
                q('Which data is used to teach the model?', ['Test data', 'Training data', 'Final data'], 1),
                q('Predicting a house price is which type of task?', ['Classification', 'Regression', 'Clustering'], 1),
                q('What does accuracy mean?', ['How fast the model runs', 'How many answers the model got right', 'How big the data is'], 1),
            ],
        },
    ],
    'Data Scientist': [
        {
            "topics": ['Python basics: variables and loops', 'Lists and dictionaries', 'Writing functions', 'Building a small data program'],
            "test": [
                q('How do you write a comment in Python?', ['// comment', '# comment', '<!-- comment -->'], 1),
                q("What is len('Rutuja')?", ['5', '6', '7'], 1),
                q('How do you get a value from a dictionary?', ['dict[key]', 'dict.key()', 'dict->key'], 0),
            ],
        },
        {
            "topics": ['Reading data with Pandas', 'Filtering rows', 'SQL: SELECT and WHERE', 'Summaries with GROUP BY'],
            "test": [
                q('Which SQL word selects only some rows?', ['FILTER', 'WHERE', 'ONLY'], 1),
                q('How do you select a column in Pandas?', ["df['column']", 'df.column()', 'df->column'], 0),
                q('How do you count total rows?', ['df.count_rows', 'len(df)', 'df.total'], 1),
            ],
        },
        {
            "topics": ['Mean, median, standard deviation', 'Probability basics', 'Making graphs from data', 'Finding patterns'],
            "test": [
                q('What shows how spread out the data is?', ['Mean', 'Standard deviation', 'Mode'], 1),
                q('What is the probability of heads when you toss a coin?', ['1', '0.5', '0.25'], 1),
                q('Which graph is good for counts by category?', ['Bar chart', 'Pie-only', 'Line-only'], 0),
            ],
        },
        {
            "topics": ['What is an ML model', 'Train-test split', 'Making predictions', 'Explaining the result'],
            "test": [
                q('Why do we split data into train and test?', ['To check the model on new data', 'To make data smaller', 'To make graphs'], 0),
                q('Detecting spam email is which type of task?', ['Regression', 'Classification', 'Sorting'], 1),
                q('A model is great on training data but poor on new data. This is called:', ['Overfitting', 'Underloading', 'Overtraining-data'], 0),
            ],
        },
    ],
    'Data Analyst': [
        {
            "topics": ['Entering data in Excel', 'Formulas like SUM and AVERAGE', 'Sort and filter', 'Making a simple chart'],
            "test": [
                q('An Excel formula starts with:', ['+', '=', '#'], 1),
                q('Which formula adds A1 to A5?', ['=SUM(A1:A5)', '=ADD(A1-A5)', '=TOTAL(A1,A5)'], 0),
                q('What shows only rows of one type?', ['Filter', 'Print', 'Freeze-only'], 0),
            ],
        },
        {
            "topics": ['Tables, rows and columns', 'Reading data with SELECT', 'Filtering with WHERE', 'Sorting with ORDER BY'],
            "test": [
                q('Which command reads all data?', ['SELECT * FROM table', 'SHOW ALL table', 'READ table'], 0),
                q('How do you sort from largest to smallest?', ['ORDER BY ... DESC', 'SORT DOWN', 'ORDER BIG'], 0),
                q('Which function counts rows?', ['COUNT(*)', 'TOTAL()', 'ROWS()'], 0),
            ],
        },
        {
            "topics": ['Average and percentage', 'Finding patterns in data', 'Choosing the right chart', 'Writing a report'],
            "test": [
                q('10 out of 50 is what percent?', ['10%', '20%', '25%'], 1),
                q('Which graph shows change over time best?', ['Line chart', 'Pie chart', 'Bar-only'], 0),
                q('What is an outlier?', ['The most common value', 'A value very different from the rest', 'The middle value'], 1),
            ],
        },
        {
            "topics": ['Importing data in Power BI', 'Building a dashboard', 'Filters and slicers', 'Sharing the dashboard'],
            "test": [
                q('What is a dashboard?', ['One page with all important charts and numbers', 'A type of database', 'A programming language'], 0),
                q('What filters data in Power BI?', ['Slicer', 'Cutter', 'Divider'], 0),
                q('Why do we build dashboards?', ['To understand data quickly', 'To hide data', 'To make the file bigger'], 0),
            ],
        },
    ],
    'DevOps': [
        {
            "topics": ['Linux commands: ls, cd, mkdir', 'Creating and reading files', 'Git: init, add, commit', 'Pushing code to GitHub'],
            "test": [
                q('Which Linux command lists files in a folder?', ['ls', 'show', 'dir-list'], 0),
                q('Which Git command saves changes?', ['git save', 'git commit', 'git store'], 1),
                q('Which command sends code to GitHub?', ['git push', 'git send', 'git upload'], 0),
            ],
        },
        {
            "topics": ['What is Docker', 'Image vs container', 'Writing a Dockerfile', 'Running a container'],
            "test": [
                q('What is a Docker container?', ['A box that runs an app with everything it needs', 'A database', 'A website'], 0),
                q('A container is created from:', ['An image', 'A folder', 'A browser'], 0),
                q('In which file do you write how to build the app?', ['docker.txt', 'Dockerfile', 'app.docker'], 1),
            ],
        },
        {
            "topics": ['What is the cloud', 'Idea of a cloud server (AWS EC2)', 'Deploying a website', 'Watching the cost'],
            "test": [
                q('What is a cloud server?', ["Someone else's computer on the internet that we use", 'A computer at home', 'A software'], 0),
                q('Which is the AWS server service?', ['EC2', 'S3-only', 'Lambda-only'], 0),
                q('What does deploy mean?', ['Deleting code', 'Putting a website online for people to use', 'Writing code'], 1),
            ],
        },
        {
            "topics": ['What is CI/CD', 'Idea of GitHub Actions', 'Running tests automatically', 'Deploying automatically'],
            "test": [
                q('What does CI mean?', ['Automatic test/build when code changes', 'Computer Internet', 'Code Inside'], 0),
                q('What does GitHub Actions do?', ['Edits photos', 'Runs automatic work when you push code', 'Does chat'], 1),
                q('What does CD mean?', ['Compact Disk', 'Automatic deploy after tests pass', 'Code Delete'], 1),
            ],
        },
    ],
}
