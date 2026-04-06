"""
Question bank for all domains.
Each domain has:
  - 10 MCQ questions (type: 'mcq')
  - 5 reasoning questions (type: 'reasoning')
  - 2 coding questions (type: 'coding')
"""

QUESTION_BANK = {
    "Python": {
        "mcq": [
            {
                "id": "py_mcq_1",
                "question": "What is the output of print(type([])) in Python?",
                "options": ["<class 'list'>", "<class 'array'>", "<class 'tuple'>", "<class 'dict'>"],
                "answer": "<class 'list'>"
            },
            {
                "id": "py_mcq_2",
                "question": "Which keyword is used to define a function in Python?",
                "options": ["func", "def", "function", "define"],
                "answer": "def"
            },
            {
                "id": "py_mcq_3",
                "question": "What does the 'len()' function return?",
                "options": ["Last element", "Length of object", "Type of object", "Memory size"],
                "answer": "Length of object"
            },
            {
                "id": "py_mcq_4",
                "question": "Which of the following is immutable in Python?",
                "options": ["List", "Dictionary", "Tuple", "Set"],
                "answer": "Tuple"
            },
            {
                "id": "py_mcq_5",
                "question": "What is the correct way to create a dictionary in Python?",
                "options": ["d = {}", "d = []", "d = ()", "d = <>"],
                "answer": "d = {}"
            },
            {
                "id": "py_mcq_6",
                "question": "Which operator is used for floor division in Python?",
                "options": ["/", "//", "%", "**"],
                "answer": "//"
            },
            {
                "id": "py_mcq_7",
                "question": "What is the output of bool(0) in Python?",
                "options": ["True", "False", "0", "None"],
                "answer": "False"
            },
            {
                "id": "py_mcq_8",
                "question": "How do you open a file for reading in Python?",
                "options": ["open('file', 'w')", "open('file', 'r')", "open('file', 'a')", "open('file', 'x')"],
                "answer": "open('file', 'r')"
            },
            {
                "id": "py_mcq_9",
                "question": "Which method removes the last element from a list?",
                "options": ["remove()", "delete()", "pop()", "discard()"],
                "answer": "pop()"
            },
            {
                "id": "py_mcq_10",
                "question": "What does PEP stand for in Python?",
                "options": ["Python Enhancement Proposal", "Python Execution Protocol", "Python Error Prevention", "Python Extension Package"],
                "answer": "Python Enhancement Proposal"
            },
        ],
        "reasoning": [
            {
                "id": "py_r_1",
                "question": "Explain the difference between a list and a tuple in Python. When would you use each?"
            },
            {
                "id": "py_r_2",
                "question": "What is the significance of indentation in Python? How does it differ from other programming languages?"
            },
            {
                "id": "py_r_3",
                "question": "Describe how Python's garbage collection works. What is reference counting?"
            },
            {
                "id": "py_r_4",
                "question": "Explain the concept of list comprehension in Python with an example of when it is preferred over a traditional loop."
            },
            {
                "id": "py_r_5",
                "question": "What are decorators in Python? Explain their purpose and provide a real-world use case."
            },
        ],
        "coding": [
            {
                "id": "py_c_1",
                "question": "Write a Python function that takes a list of numbers and returns a new list with only the even numbers, using list comprehension."
            },
            {
                "id": "py_c_2",
                "question": "Write a Python program to check if a given string is a palindrome (reads the same forwards and backwards)."
            },
        ]
    },

    "Python + Web Design": {
        "mcq": [
            {"id": "pwd_mcq_1", "question": "Which Python framework is commonly used for web development?", "options": ["Django", "NumPy", "Pandas", "Matplotlib"], "answer": "Django"},
            {"id": "pwd_mcq_2", "question": "What does CSS stand for?", "options": ["Computer Style Sheets", "Cascading Style Sheets", "Creative Style System", "Colorful Style Syntax"], "answer": "Cascading Style Sheets"},
            {"id": "pwd_mcq_3", "question": "Which HTML tag is used to define a hyperlink?", "options": ["<link>", "<href>", "<a>", "<url>"], "answer": "<a>"},
            {"id": "pwd_mcq_4", "question": "What is the purpose of Bootstrap in web design?", "options": ["Database management", "Server-side scripting", "Responsive CSS framework", "Version control"], "answer": "Responsive CSS framework"},
            {"id": "pwd_mcq_5", "question": "Which Python library is used for templating in Flask?", "options": ["Jinja2", "Mako", "Django", "Chameleon"], "answer": "Jinja2"},
            {"id": "pwd_mcq_6", "question": "What does the 'box model' in CSS consist of?", "options": ["margin, border, padding, content", "header, body, footer", "top, right, bottom, left", "width, height, color, font"], "answer": "margin, border, padding, content"},
            {"id": "pwd_mcq_7", "question": "Which CSS property is used to change text color?", "options": ["text-color", "font-color", "color", "foreground"], "answer": "color"},
            {"id": "pwd_mcq_8", "question": "What is the correct syntax for a Python dictionary?", "options": ["[key: value]", "{key: value}", "(key: value)", "<key: value>"], "answer": "{key: value}"},
            {"id": "pwd_mcq_9", "question": "Which HTML element is used to define the largest heading?", "options": ["<h6>", "<heading>", "<h1>", "<head>"], "answer": "<h1>"},
            {"id": "pwd_mcq_10", "question": "What does WSGI stand for?", "options": ["Web Server Gateway Interface", "Web Script Gateway Integration", "Wide Server Group Interface", "Web Standard Gateway Input"], "answer": "Web Server Gateway Interface"},
        ],
        "reasoning": [
            {"id": "pwd_r_1", "question": "Explain how Python backend and HTML/CSS frontend communicate in a web application. Describe the request-response cycle."},
            {"id": "pwd_r_2", "question": "What is responsive web design? Why is it important and how do CSS media queries help achieve it?"},
            {"id": "pwd_r_3", "question": "Compare Django and Flask as Python web frameworks. What are the advantages and disadvantages of each?"},
            {"id": "pwd_r_4", "question": "Explain the concept of CSS specificity. How does the browser decide which CSS rule applies when there are conflicts?"},
            {"id": "pwd_r_5", "question": "What is a virtual environment in Python and why is it important for web development projects?"},
        ],
        "coding": [
            {"id": "pwd_c_1", "question": "Write a simple Flask route that accepts a name parameter from the URL and returns an HTML response greeting the user by name."},
            {"id": "pwd_c_2", "question": "Write CSS code to create a responsive navigation bar that collapses on mobile screens. Include at least 4 menu items."},
        ]
    },

    "Python Full Stack": {
        "mcq": [
            {"id": "pfs_mcq_1", "question": "What is Django ORM?", "options": ["Object Relational Mapper", "Online Resource Manager", "Open Runtime Module", "Output Rendering Method"], "answer": "Object Relational Mapper"},
            {"id": "pfs_mcq_2", "question": "Which command is used to run Django migrations?", "options": ["python manage.py runmigrations", "python manage.py migrate", "python manage.py makemigrations", "python manage.py db update"], "answer": "python manage.py migrate"},
            {"id": "pfs_mcq_3", "question": "What is REST API?", "options": ["Representational State Transfer", "Remote Execution System Transfer", "Rapid Exchange of Structured Text", "Resource Encoding and Storage Transfer"], "answer": "Representational State Transfer"},
            {"id": "pfs_mcq_4", "question": "Which HTTP method is used to update a resource?", "options": ["GET", "POST", "PUT", "DELETE"], "answer": "PUT"},
            {"id": "pfs_mcq_5", "question": "What is the purpose of Django's urls.py?", "options": ["Store database settings", "Define URL patterns", "Manage static files", "Configure templates"], "answer": "Define URL patterns"},
            {"id": "pfs_mcq_6", "question": "What does JSON stand for?", "options": ["JavaScript Object Notation", "Java Structured Object Network", "JavaScript Ordered Naming", "Joint Script Object Notation"], "answer": "JavaScript Object Notation"},
            {"id": "pfs_mcq_7", "question": "Which Python library is commonly used to make HTTP requests?", "options": ["urllib2", "httplib", "requests", "socket"], "answer": "requests"},
            {"id": "pfs_mcq_8", "question": "What is the purpose of CSRF token in Django?", "options": ["Caching responses", "Preventing cross-site request forgery", "Compressing static files", "Managing user sessions"], "answer": "Preventing cross-site request forgery"},
            {"id": "pfs_mcq_9", "question": "What is a Django model?", "options": ["A Python class that maps to a database table", "An HTML template", "A URL configuration", "A middleware function"], "answer": "A Python class that maps to a database table"},
            {"id": "pfs_mcq_10", "question": "Which status code indicates a successful HTTP response?", "options": ["404", "500", "200", "301"], "answer": "200"},
        ],
        "reasoning": [
            {"id": "pfs_r_1", "question": "Explain the MVC (Model-View-Controller) architecture and how Django implements it as MVT (Model-View-Template)."},
            {"id": "pfs_r_2", "question": "What are Django signals? When would you use them instead of overriding model methods?"},
            {"id": "pfs_r_3", "question": "Explain database normalization. Why is it important for full-stack applications?"},
            {"id": "pfs_r_4", "question": "What is the difference between session-based authentication and token-based authentication (JWT)? Which is better for full-stack apps?"},
            {"id": "pfs_r_5", "question": "Describe the process of deploying a Django application to production. What are the key considerations?"},
        ],
        "coding": [
            {"id": "pfs_c_1", "question": "Write a Django model for a 'BlogPost' with fields: title, content, author, created_at, and published. Include a __str__ method."},
            {"id": "pfs_c_2", "question": "Write a Django view function that retrieves all published blog posts from the database and returns them as JSON."},
        ]
    },

    "Web Design": {
        "mcq": [
            {"id": "wd_mcq_1", "question": "Which property in CSS is used to create flexible layouts?", "options": ["float", "flexbox (display: flex)", "position: absolute", "margin: auto"], "answer": "flexbox (display: flex)"},
            {"id": "wd_mcq_2", "question": "What is the purpose of the HTML <meta> tag?", "options": ["Define metadata", "Create hyperlinks", "Add images", "Style elements"], "answer": "Define metadata"},
            {"id": "wd_mcq_3", "question": "Which CSS unit is relative to the viewport width?", "options": ["px", "em", "vw", "rem"], "answer": "vw"},
            {"id": "wd_mcq_4", "question": "What is the correct HTML for inserting an image?", "options": ["<image src='img.jpg'>", "<img href='img.jpg'>", "<img src='img.jpg'>", "<picture src='img.jpg'>"], "answer": "<img src='img.jpg'>"},
            {"id": "wd_mcq_5", "question": "Which CSS property controls the spacing between elements?", "options": ["spacing", "gap (with flexbox/grid)", "distance", "separation"], "answer": "gap (with flexbox/grid)"},
            {"id": "wd_mcq_6", "question": "What does SEO stand for?", "options": ["Search Engine Optimization", "Site Editing Operations", "Structured Element Organization", "Server Encoding Output"], "answer": "Search Engine Optimization"},
            {"id": "wd_mcq_7", "question": "Which HTML5 element defines navigation links?", "options": ["<menu>", "<nav>", "<links>", "<navigation>"], "answer": "<nav>"},
            {"id": "wd_mcq_8", "question": "What is the default display value of a <div> element?", "options": ["inline", "block", "inline-block", "flex"], "answer": "block"},
            {"id": "wd_mcq_9", "question": "Which tool is commonly used for web design mockups?", "options": ["Figma", "Eclipse", "MATLAB", "Postman"], "answer": "Figma"},
            {"id": "wd_mcq_10", "question": "What is the purpose of alt attribute in <img> tag?", "options": ["Alternate link URL", "Alternative text for accessibility", "Animation label", "Alignment type"], "answer": "Alternative text for accessibility"},
        ],
        "reasoning": [
            {"id": "wd_r_1", "question": "Explain the principles of good UX design. How do they influence web layout decisions?"},
            {"id": "wd_r_2", "question": "What is the difference between UI and UX? How do they work together in web design?"},
            {"id": "wd_r_3", "question": "Explain CSS Grid vs Flexbox. When would you choose one over the other?"},
            {"id": "wd_r_4", "question": "What is web accessibility (a11y)? Describe at least 3 practices to make a website more accessible."},
            {"id": "wd_r_5", "question": "What is mobile-first design? Why is it considered a best practice in modern web development?"},
        ],
        "coding": [
            {"id": "wd_c_1", "question": "Write HTML and CSS code for a responsive card component that displays an image, title, description, and a button. It should look good on both mobile and desktop."},
            {"id": "wd_c_2", "question": "Create a CSS-only animated loading spinner. The animation should rotate continuously."},
        ]
    },

    "Core Java": {
        "mcq": [
            {"id": "cj_mcq_1", "question": "What is the size of int data type in Java?", "options": ["8 bits", "16 bits", "32 bits", "64 bits"], "answer": "32 bits"},
            {"id": "cj_mcq_2", "question": "Which keyword is used to inherit a class in Java?", "options": ["implements", "extends", "inherits", "super"], "answer": "extends"},
            {"id": "cj_mcq_3", "question": "What is the default value of a boolean variable in Java?", "options": ["true", "false", "null", "0"], "answer": "false"},
            {"id": "cj_mcq_4", "question": "Which method must be implemented by a class implementing Runnable?", "options": ["start()", "execute()", "run()", "thread()"], "answer": "run()"},
            {"id": "cj_mcq_5", "question": "What does JVM stand for?", "options": ["Java Virtual Machine", "Java Variable Manager", "Java Version Module", "Java Vendor Management"], "answer": "Java Virtual Machine"},
            {"id": "cj_mcq_6", "question": "Which collection class allows duplicate elements and maintains insertion order?", "options": ["HashSet", "TreeSet", "ArrayList", "HashMap"], "answer": "ArrayList"},
            {"id": "cj_mcq_7", "question": "What is the parent class of all classes in Java?", "options": ["Base", "Main", "Object", "Root"], "answer": "Object"},
            {"id": "cj_mcq_8", "question": "Which keyword prevents a method from being overridden?", "options": ["static", "private", "final", "abstract"], "answer": "final"},
            {"id": "cj_mcq_9", "question": "What is the correct way to declare a constant in Java?", "options": ["const int X = 5;", "final int X = 5;", "static int X = 5;", "fixed int X = 5;"], "answer": "final int X = 5;"},
            {"id": "cj_mcq_10", "question": "Which exception is thrown when dividing by zero in Java?", "options": ["NullPointerException", "ArithmeticException", "NumberFormatException", "IndexOutOfBoundsException"], "answer": "ArithmeticException"},
        ],
        "reasoning": [
            {"id": "cj_r_1", "question": "Explain the four pillars of Object-Oriented Programming in Java with examples."},
            {"id": "cj_r_2", "question": "What is the difference between an interface and an abstract class in Java? When would you use each?"},
            {"id": "cj_r_3", "question": "Explain Java's exception handling mechanism. What is the difference between checked and unchecked exceptions?"},
            {"id": "cj_r_4", "question": "What is the Java Collections Framework? Explain the hierarchy of Collection interfaces."},
            {"id": "cj_r_5", "question": "Explain the concept of multithreading in Java. What problems can arise and how do you handle them?"},
        ],
        "coding": [
            {"id": "cj_c_1", "question": "Write a Java program to implement a simple Stack data structure with push, pop, and peek operations using an ArrayList."},
            {"id": "cj_c_2", "question": "Write a Java method that takes an array of integers and returns the second largest element without sorting the array."},
        ]
    },

    "Core Java + Advanced Java": {
        "mcq": [
            {"id": "cjaj_mcq_1", "question": "What is a Servlet in Java?", "options": ["A Java class for database access", "A server-side Java program that handles HTTP requests", "A frontend framework", "A testing library"], "answer": "A server-side Java program that handles HTTP requests"},
            {"id": "cjaj_mcq_2", "question": "What does JDBC stand for?", "options": ["Java Database Connectivity", "Java Data Bridge Connection", "Java Direct Binary Communication", "Java Distributed Base Class"], "answer": "Java Database Connectivity"},
            {"id": "cjaj_mcq_3", "question": "Which annotation marks a Java class as a Spring Bean?", "options": ["@Bean", "@Component", "@Service", "All of the above"], "answer": "All of the above"},
            {"id": "cjaj_mcq_4", "question": "What is Hibernate used for in Java?", "options": ["GUI development", "Object-Relational Mapping (ORM)", "Network programming", "Unit testing"], "answer": "Object-Relational Mapping (ORM)"},
            {"id": "cjaj_mcq_5", "question": "What is the purpose of the @Override annotation?", "options": ["Create new methods", "Mark methods that override superclass methods", "Make methods final", "Increase performance"], "answer": "Mark methods that override superclass methods"},
            {"id": "cjaj_mcq_6", "question": "Which Java EE component handles business logic?", "options": ["Servlets", "JSP", "EJB (Enterprise JavaBeans)", "JSTL"], "answer": "EJB (Enterprise JavaBeans)"},
            {"id": "cjaj_mcq_7", "question": "What is dependency injection in Spring?", "options": ["Injecting SQL into queries", "Providing required objects to a class externally", "Importing Java packages", "Adding new features to existing classes"], "answer": "Providing required objects to a class externally"},
            {"id": "cjaj_mcq_8", "question": "What is the default scope of a Spring Bean?", "options": ["prototype", "request", "session", "singleton"], "answer": "singleton"},
            {"id": "cjaj_mcq_9", "question": "Which design pattern does Iterator implement?", "options": ["Factory", "Behavioral", "Singleton", "Decorator"], "answer": "Behavioral"},
            {"id": "cjaj_mcq_10", "question": "What does JSP stand for?", "options": ["Java Server Pages", "Java Static Protocol", "Java Scripting Platform", "Java Servlet Program"], "answer": "Java Server Pages"},
        ],
        "reasoning": [
            {"id": "cjaj_r_1", "question": "Explain the lifecycle of a Java Servlet. What methods are called during each phase?"},
            {"id": "cjaj_r_2", "question": "What is the difference between forward() and sendRedirect() in Servlets? When would you use each?"},
            {"id": "cjaj_r_3", "question": "Explain the concept of Spring IoC (Inversion of Control) and how it differs from traditional object creation."},
            {"id": "cjaj_r_4", "question": "What is connection pooling in JDBC? Why is it important for enterprise applications?"},
            {"id": "cjaj_r_5", "question": "Describe the difference between @RestController and @Controller annotations in Spring MVC."},
        ],
        "coding": [
            {"id": "cjaj_c_1", "question": "Write a Java Servlet that handles a POST request with 'username' and 'password' parameters and returns a JSON response indicating success or failure."},
            {"id": "cjaj_c_2", "question": "Write a Java method using JDBC to insert a Student record (name, age, course) into a database table and handle SQL exceptions properly."},
        ]
    },

    "Java Full Stack": {
        "mcq": [
            {"id": "jfs_mcq_1", "question": "Which front-end framework is commonly paired with Spring Boot?", "options": ["Django", "Angular/React", "Laravel", "Rails"], "answer": "Angular/React"},
            {"id": "jfs_mcq_2", "question": "What is Spring Boot?", "options": ["A Java IDE", "A framework that simplifies Spring application setup", "A database management tool", "A testing framework"], "answer": "A framework that simplifies Spring application setup"},
            {"id": "jfs_mcq_3", "question": "Which annotation is used to define a REST endpoint in Spring Boot?", "options": ["@Endpoint", "@RequestMapping", "@RestController + @GetMapping", "@Route"], "answer": "@RestController + @GetMapping"},
            {"id": "jfs_mcq_4", "question": "What is Maven used for in Java projects?", "options": ["Testing", "UI Design", "Dependency management and build automation", "Database migrations"], "answer": "Dependency management and build automation"},
            {"id": "jfs_mcq_5", "question": "Which HTTP status code means 'Resource Not Found'?", "options": ["200", "401", "404", "500"], "answer": "404"},
            {"id": "jfs_mcq_6", "question": "What is JPA?", "options": ["Java Processing API", "Java Persistence API", "Java Protocol Architecture", "Java Primary Application"], "answer": "Java Persistence API"},
            {"id": "jfs_mcq_7", "question": "Which tool is used for API testing in Java full-stack development?", "options": ["JUnit", "Postman", "Selenium", "Maven"], "answer": "Postman"},
            {"id": "jfs_mcq_8", "question": "What does CORS stand for?", "options": ["Cross-Origin Resource Sharing", "Client Object Rendering System", "Compiled Output Runtime Service", "Component Object Resolution Standard"], "answer": "Cross-Origin Resource Sharing"},
            {"id": "jfs_mcq_9", "question": "Which annotation maps a Java class to a database table in JPA?", "options": ["@Table", "@Database", "@Entity", "@Model"], "answer": "@Entity"},
            {"id": "jfs_mcq_10", "question": "What is the purpose of the application.properties file in Spring Boot?", "options": ["HTML template configuration", "Application configuration settings", "JavaScript configuration", "Test case definitions"], "answer": "Application configuration settings"},
        ],
        "reasoning": [
            {"id": "jfs_r_1", "question": "Explain how Spring Security works. What is the filter chain and how does authentication flow through it?"},
            {"id": "jfs_r_2", "question": "What is microservices architecture? How does it differ from monolithic applications?"},
            {"id": "jfs_r_3", "question": "Describe the role of Docker in a Java full-stack deployment. What problems does containerization solve?"},
            {"id": "jfs_r_4", "question": "What is the purpose of an API Gateway in microservices? Name some common features it provides."},
            {"id": "jfs_r_5", "question": "Explain the N-tier architecture in Java full-stack applications. What responsibilities does each layer have?"},
        ],
        "coding": [
            {"id": "jfs_c_1", "question": "Write a Spring Boot REST controller with GET and POST endpoints for a 'Product' entity with fields: id, name, price, quantity."},
            {"id": "jfs_c_2", "question": "Write a React component that fetches a list of products from a Spring Boot API and displays them in a table with Name, Price, and Quantity columns."},
        ]
    },

    "Web Design + React": {
        "mcq": [
            {"id": "wdr_mcq_1", "question": "What is JSX in React?", "options": ["JavaScript XML syntax extension", "A new programming language", "A CSS preprocessor", "A database query language"], "answer": "JavaScript XML syntax extension"},
            {"id": "wdr_mcq_2", "question": "Which React hook is used for side effects?", "options": ["useState", "useEffect", "useContext", "useReducer"], "answer": "useEffect"},
            {"id": "wdr_mcq_3", "question": "What is the virtual DOM in React?", "options": ["A copy of the real DOM for efficient updates", "A server-side rendering technique", "A CSS-in-JS library", "A testing framework"], "answer": "A copy of the real DOM for efficient updates"},
            {"id": "wdr_mcq_4", "question": "Which CSS framework works best with React?", "options": ["Bootstrap", "Tailwind CSS", "Material UI", "All of the above"], "answer": "All of the above"},
            {"id": "wdr_mcq_5", "question": "What is a React component?", "options": ["A JavaScript function or class that returns UI", "A CSS stylesheet", "A HTML file", "A database schema"], "answer": "A JavaScript function or class that returns UI"},
            {"id": "wdr_mcq_6", "question": "How do you pass data from parent to child in React?", "options": ["Using state", "Using props", "Using context", "Using refs"], "answer": "Using props"},
            {"id": "wdr_mcq_7", "question": "What is the purpose of key prop in React lists?", "options": ["Styling list items", "Helping React identify which items changed", "Setting item order", "Enabling click events"], "answer": "Helping React identify which items changed"},
            {"id": "wdr_mcq_8", "question": "Which command creates a new React application?", "options": ["react init app", "create-react-app myapp", "npm start react", "react new myapp"], "answer": "create-react-app myapp"},
            {"id": "wdr_mcq_9", "question": "What does useState return?", "options": ["Only the state value", "Only the setter function", "An array with state value and setter function", "A promise"], "answer": "An array with state value and setter function"},
            {"id": "wdr_mcq_10", "question": "What is Figma used for in Web Design + React workflow?", "options": ["Writing React code", "UI/UX prototyping and design", "Database design", "API testing"], "answer": "UI/UX prototyping and design"},
        ],
        "reasoning": [
            {"id": "wdr_r_1", "question": "Explain the React component lifecycle. How do hooks like useEffect replace lifecycle methods in class components?"},
            {"id": "wdr_r_2", "question": "What is state management in React? Compare local state with global state management solutions like Redux or Context API."},
            {"id": "wdr_r_3", "question": "Explain the concept of controlled vs uncontrolled components in React forms. When would you use each?"},
            {"id": "wdr_r_4", "question": "What is code splitting in React? How does React.lazy() help improve application performance?"},
            {"id": "wdr_r_5", "question": "Describe how you would implement a design system using React components. What are the benefits of a component library?"},
        ],
        "coding": [
            {"id": "wdr_c_1", "question": "Write a React functional component for a reusable Modal with props: isOpen, onClose, title, and children. Style it with inline CSS."},
            {"id": "wdr_c_2", "question": "Write a React component with a search input that filters a list of names in real-time as the user types."},
        ]
    },

    "MERN": {
        "mcq": [
            {"id": "mern_mcq_1", "question": "What does MERN stand for?", "options": ["MongoDB, Express, React, Node", "MySQL, Express, React, Node", "MongoDB, Ember, React, Nginx", "MongoDB, Express, Redux, Node"], "answer": "MongoDB, Express, React, Node"},
            {"id": "mern_mcq_2", "question": "Which database is used in the MERN stack?", "options": ["MySQL", "PostgreSQL", "MongoDB", "SQLite"], "answer": "MongoDB"},
            {"id": "mern_mcq_3", "question": "What is Express.js?", "options": ["A CSS framework", "A React UI library", "A minimal Node.js web framework", "A database ORM"], "answer": "A minimal Node.js web framework"},
            {"id": "mern_mcq_4", "question": "What is Mongoose in the MERN stack?", "options": ["A test framework", "An ODM for MongoDB", "A React state manager", "A Node.js HTTP server"], "answer": "An ODM for MongoDB"},
            {"id": "mern_mcq_5", "question": "Which port does Node.js run on by default?", "options": ["8080", "3000", "5000", "There is no default"], "answer": "There is no default"},
            {"id": "mern_mcq_6", "question": "What is JWT used for in MERN applications?", "options": ["Database queries", "UI rendering", "Authentication and authorization", "File uploads"], "answer": "Authentication and authorization"},
            {"id": "mern_mcq_7", "question": "What is npm?", "options": ["Node Package Manager", "Node Project Module", "New Programming Method", "Network Protocol Manager"], "answer": "Node Package Manager"},
            {"id": "mern_mcq_8", "question": "Which hook is used to manage complex state in React?", "options": ["useState", "useEffect", "useReducer", "useMemo"], "answer": "useReducer"},
            {"id": "mern_mcq_9", "question": "What does the 'M' represent in CRUD operations?", "options": ["Modify", "Maintain", "There is no M in CRUD", "Method"], "answer": "There is no M in CRUD"},
            {"id": "mern_mcq_10", "question": "What is the purpose of .env file in a MERN project?", "options": ["Store environment variables securely", "Define React components", "Configure MongoDB schema", "Set up routing"], "answer": "Store environment variables securely"},
        ],
        "reasoning": [
            {"id": "mern_r_1", "question": "Explain how authentication works in a MERN application using JWT. Describe the entire flow from login to accessing protected routes."},
            {"id": "mern_r_2", "question": "What is the difference between SQL and NoSQL databases? Why is MongoDB chosen for the MERN stack?"},
            {"id": "mern_r_3", "question": "Explain how React Router works. What is the difference between BrowserRouter and HashRouter?"},
            {"id": "mern_r_4", "question": "What is middleware in Express.js? Explain the middleware chain with a practical example."},
            {"id": "mern_r_5", "question": "Describe how you would handle file uploads in a MERN application. What libraries and strategies would you use?"},
        ],
        "coding": [
            {"id": "mern_c_1", "question": "Write an Express.js route handler for a POST /api/users endpoint that validates input (name, email, password), hashes the password, and saves to MongoDB using Mongoose."},
            {"id": "mern_c_2", "question": "Write a React component with a form that submits user registration data to a backend API using fetch/axios and handles loading state and error messages."},
        ]
    },

    "Python + MySQL": {
        "mcq": [
            {"id": "pmy_mcq_1", "question": "Which Python library is used to connect to MySQL?", "options": ["pymongo", "mysql-connector-python", "psycopg2", "sqlite3"], "answer": "mysql-connector-python"},
            {"id": "pmy_mcq_2", "question": "What SQL command retrieves data from a table?", "options": ["INSERT", "UPDATE", "SELECT", "DELETE"], "answer": "SELECT"},
            {"id": "pmy_mcq_3", "question": "Which SQL clause filters results?", "options": ["GROUP BY", "ORDER BY", "WHERE", "HAVING"], "answer": "WHERE"},
            {"id": "pmy_mcq_4", "question": "What is a PRIMARY KEY in SQL?", "options": ["The first column in a table", "A unique identifier for each record", "An encrypted column", "A foreign table reference"], "answer": "A unique identifier for each record"},
            {"id": "pmy_mcq_5", "question": "Which SQL JOIN returns all rows from both tables?", "options": ["INNER JOIN", "LEFT JOIN", "RIGHT JOIN", "FULL OUTER JOIN"], "answer": "FULL OUTER JOIN"},
            {"id": "pmy_mcq_6", "question": "What does cursor.execute() do in Python MySQL?", "options": ["Creates a database", "Executes a SQL query", "Closes the connection", "Fetches results"], "answer": "Executes a SQL query"},
            {"id": "pmy_mcq_7", "question": "Which SQL aggregate function finds the average?", "options": ["SUM()", "MAX()", "AVG()", "COUNT()"], "answer": "AVG()"},
            {"id": "pmy_mcq_8", "question": "What is the purpose of connection.commit() in Python MySQL?", "options": ["Close the database", "Save changes to database", "Roll back changes", "List all tables"], "answer": "Save changes to database"},
            {"id": "pmy_mcq_9", "question": "Which SQL keyword removes duplicate results?", "options": ["UNIQUE", "DISTINCT", "NODUPLICATE", "FILTER"], "answer": "DISTINCT"},
            {"id": "pmy_mcq_10", "question": "What is a FOREIGN KEY?", "options": ["A key from another country", "A key that links two tables", "A non-primary unique key", "An encrypted primary key"], "answer": "A key that links two tables"},
        ],
        "reasoning": [
            {"id": "pmy_r_1", "question": "Explain SQL injection attacks. How do parameterized queries in Python MySQL connector prevent them?"},
            {"id": "pmy_r_2", "question": "What is database normalization? Explain 1NF, 2NF, and 3NF with examples."},
            {"id": "pmy_r_3", "question": "Explain the difference between INNER JOIN, LEFT JOIN, and FULL OUTER JOIN with real-world examples."},
            {"id": "pmy_r_4", "question": "What are database indexes? When should you use them and what are their trade-offs?"},
            {"id": "pmy_r_5", "question": "Explain connection pooling in Python MySQL applications. Why is it important for performance?"},
        ],
        "coding": [
            {"id": "pmy_c_1", "question": "Write a Python function using mysql-connector to insert a student record (name, age, course) into a 'students' table and handle any database errors."},
            {"id": "pmy_c_2", "question": "Write a Python function that retrieves all students from a MySQL database where the course matches a given parameter. Use parameterized queries to prevent SQL injection."},
        ]
    },

    "Python + Excel": {
        "mcq": [
            {"id": "pxl_mcq_1", "question": "Which Python library is primarily used for Excel operations?", "options": ["numpy", "matplotlib", "openpyxl", "scipy"], "answer": "openpyxl"},
            {"id": "pxl_mcq_2", "question": "Which pandas function reads an Excel file?", "options": ["pd.read_csv()", "pd.read_excel()", "pd.open_excel()", "pd.load_excel()"], "answer": "pd.read_excel()"},
            {"id": "pxl_mcq_3", "question": "What does df.shape return in pandas?", "options": ["Column names", "Row count only", "(rows, columns) tuple", "Data types"], "answer": "(rows, columns) tuple"},
            {"id": "pxl_mcq_4", "question": "Which method is used to write a DataFrame to Excel?", "options": ["df.save_excel()", "df.to_excel()", "df.write_excel()", "df.export_excel()"], "answer": "df.to_excel()"},
            {"id": "pxl_mcq_5", "question": "What does df.dropna() do?", "options": ["Drops all columns", "Removes rows with missing values", "Fills NaN with 0", "Resets the index"], "answer": "Removes rows with missing values"},
            {"id": "pxl_mcq_6", "question": "Which pandas function groups data?", "options": ["df.sort()", "df.groupby()", "df.cluster()", "df.partition()"], "answer": "df.groupby()"},
            {"id": "pxl_mcq_7", "question": "What library creates Excel charts programmatically?", "options": ["xlrd", "openpyxl", "xlwt", "Both openpyxl and xlwt"], "answer": "openpyxl"},
            {"id": "pxl_mcq_8", "question": "What is the purpose of df.pivot_table()?", "options": ["Sort DataFrame", "Create a pivot table summary", "Merge two DataFrames", "Filter rows"], "answer": "Create a pivot table summary"},
            {"id": "pxl_mcq_9", "question": "Which method shows basic statistics of a DataFrame?", "options": ["df.info()", "df.head()", "df.describe()", "df.summary()"], "answer": "df.describe()"},
            {"id": "pxl_mcq_10", "question": "How do you select multiple columns from a pandas DataFrame?", "options": ["df['col1', 'col2']", "df[['col1', 'col2']]", "df.get('col1', 'col2')", "df.select('col1', 'col2')"], "answer": "df[['col1', 'col2']]"},
        ],
        "reasoning": [
            {"id": "pxl_r_1", "question": "Explain the difference between openpyxl and pandas for Excel operations. When would you use one over the other?"},
            {"id": "pxl_r_2", "question": "What is data cleaning in the context of Python + Excel? Describe common data quality issues and how to handle them."},
            {"id": "pxl_r_3", "question": "Explain how you would automate a monthly sales report generation using Python and Excel. What steps are involved?"},
            {"id": "pxl_r_4", "question": "What are the advantages of using pandas over Excel formulas for data analysis? When would you prefer Excel?"},
            {"id": "pxl_r_5", "question": "Describe how you would merge data from multiple Excel sheets and perform analysis using pandas."},
        ],
        "coding": [
            {"id": "pxl_c_1", "question": "Write a Python script using pandas to read an Excel file, filter rows where 'Sales' > 1000, calculate the total and average sales, and write the results to a new Excel file."},
            {"id": "pxl_c_2", "question": "Write a Python function using openpyxl to create an Excel file with formatted headers (bold, colored background), add 5 rows of student data, and auto-fit column widths."},
        ]
    },

    "Excel + SQL": {
        "mcq": [
            {"id": "esql_mcq_1", "question": "Which Excel function performs a vertical lookup?", "options": ["HLOOKUP", "XLOOKUP", "VLOOKUP", "MATCH"], "answer": "VLOOKUP"},
            {"id": "esql_mcq_2", "question": "What SQL command adds a new row to a table?", "options": ["ADD", "CREATE", "INSERT INTO", "APPEND"], "answer": "INSERT INTO"},
            {"id": "esql_mcq_3", "question": "Which Excel function counts cells based on criteria?", "options": ["COUNT", "SUM", "COUNTIF", "SUMIF"], "answer": "COUNTIF"},
            {"id": "esql_mcq_4", "question": "What does SQL GROUP BY do?", "options": ["Sorts results", "Groups rows with same values for aggregate functions", "Filters records", "Joins tables"], "answer": "Groups rows with same values for aggregate functions"},
            {"id": "esql_mcq_5", "question": "Which Excel feature creates interactive data summaries?", "options": ["Charts", "Macros", "Pivot Tables", "Conditional Formatting"], "answer": "Pivot Tables"},
            {"id": "esql_mcq_6", "question": "Which SQL clause is used with aggregate functions to filter groups?", "options": ["WHERE", "HAVING", "GROUP BY", "ORDER BY"], "answer": "HAVING"},
            {"id": "esql_mcq_7", "question": "What does Excel's IF function return?", "options": ["Always TRUE or FALSE", "A value based on a logical test", "The count of cells", "The sum of a range"], "answer": "A value based on a logical test"},
            {"id": "esql_mcq_8", "question": "Which SQL function returns the number of rows?", "options": ["SUM()", "MAX()", "COUNT()", "AVG()"], "answer": "COUNT()"},
            {"id": "esql_mcq_9", "question": "What Excel shortcut applies a filter to a dataset?", "options": ["Ctrl+F", "Ctrl+Shift+L", "Ctrl+D", "Alt+F"], "answer": "Ctrl+Shift+L"},
            {"id": "esql_mcq_10", "question": "Which SQL clause sorts the result set?", "options": ["SORT BY", "ARRANGE BY", "ORDER BY", "GROUP BY"], "answer": "ORDER BY"},
        ],
        "reasoning": [
            {"id": "esql_r_1", "question": "Compare Excel VLOOKUP and SQL JOIN operations. What are the limitations of VLOOKUP that SQL overcomes?"},
            {"id": "esql_r_2", "question": "Explain when you would choose SQL over Excel for data analysis. What factors influence this decision?"},
            {"id": "esql_r_3", "question": "What are Excel Pivot Tables? How do they compare to SQL GROUP BY queries?"},
            {"id": "esql_r_4", "question": "Describe a scenario where you would use Excel and SQL together in a data analysis workflow."},
            {"id": "esql_r_5", "question": "What are the best practices for organizing data in Excel for SQL-like querying? What rules should your data follow?"},
        ],
        "coding": [
            {"id": "esql_c_1", "question": "Write a SQL query to find the top 5 customers by total purchase amount, including their name, number of orders, and total amount spent. The query should join Customers and Orders tables."},
            {"id": "esql_c_2", "question": "Describe the Excel formulas you would use to create a dashboard that shows: total sales by month, percentage change from previous month, and highlights months where sales dropped by more than 10%."},
        ]
    },

    "Power BI": {
        "mcq": [
            {"id": "pbi_mcq_1", "question": "What language is used for data transformation in Power BI?", "options": ["SQL", "Python", "M (Power Query)", "DAX"], "answer": "M (Power Query)"},
            {"id": "pbi_mcq_2", "question": "What does DAX stand for?", "options": ["Data Access Exchange", "Data Analysis Expressions", "Dynamic Analytics Extension", "Database Aggregation XML"], "answer": "Data Analysis Expressions"},
            {"id": "pbi_mcq_3", "question": "Which type of relationship cardinality is most common in Power BI?", "options": ["Many-to-many", "One-to-one", "One-to-many", "Zero-to-one"], "answer": "One-to-many"},
            {"id": "pbi_mcq_4", "question": "What is a calculated column in Power BI?", "options": ["A column computed during query refresh", "A column added using DAX formula", "A column imported from SQL", "A visually formatted column"], "answer": "A column added using DAX formula"},
            {"id": "pbi_mcq_5", "question": "Which DAX function calculates cumulative totals?", "options": ["SUMX()", "CALCULATE()", "TOTALYTD()", "RELATED()"], "answer": "TOTALYTD()"},
            {"id": "pbi_mcq_6", "question": "What is the Power BI gateway used for?", "options": ["Publishing reports online", "Connecting to on-premises data sources", "Creating custom visuals", "Scheduling email reports"], "answer": "Connecting to on-premises data sources"},
            {"id": "pbi_mcq_7", "question": "What is a 'Slicer' in Power BI?", "options": ["A data cleaning tool", "A visual filter control", "A DAX function", "A report type"], "answer": "A visual filter control"},
            {"id": "pbi_mcq_8", "question": "Which Power BI license is required to share reports in workspaces?", "options": ["Power BI Free", "Power BI Pro", "Power BI Desktop", "Power BI Premium only"], "answer": "Power BI Pro"},
            {"id": "pbi_mcq_9", "question": "What is a Star Schema in Power BI?", "options": ["A chart type", "A data modeling pattern with fact and dimension tables", "A Power Query step", "A DAX formula pattern"], "answer": "A data modeling pattern with fact and dimension tables"},
            {"id": "pbi_mcq_10", "question": "Which feature allows Power BI to automatically detect relationships?", "options": ["Auto-detect", "Auto relationship", "Manage relationships > Autodetect", "Smart connect"], "answer": "Manage relationships > Autodetect"},
        ],
        "reasoning": [
            {"id": "pbi_r_1", "question": "Explain the difference between a measure and a calculated column in Power BI. When should you use each?"},
            {"id": "pbi_r_2", "question": "What is row-level security (RLS) in Power BI? How would you implement it for a sales dashboard where each regional manager should only see their region's data?"},
            {"id": "pbi_r_3", "question": "Explain the concept of filter context and row context in DAX. How do they affect calculations?"},
            {"id": "pbi_r_4", "question": "What is the importance of a date table in Power BI? How do you create and link one to your data model?"},
            {"id": "pbi_r_5", "question": "Describe the process of publishing a Power BI report to Power BI Service and setting up automated data refresh."},
        ],
        "coding": [
            {"id": "pbi_c_1", "question": "Write DAX formulas to calculate: (1) Total Sales, (2) Sales for Previous Year using SAMEPERIODLASTYEAR, (3) Year-over-Year Growth percentage."},
            {"id": "pbi_c_2", "question": "Write Power Query M code to merge two tables (Sales and Products) on ProductID, filter for rows where Sales > 500, and add a custom column that categorizes sales as 'High', 'Medium', or 'Low'."},
        ]
    },

    "Excel + SQL + Power BI": {
        "mcq": [
            {"id": "esp_mcq_1", "question": "Which tool is best for building interactive dashboards from multiple data sources?", "options": ["Excel", "SQL", "Power BI", "Notepad"], "answer": "Power BI"},
            {"id": "esp_mcq_2", "question": "What SQL operation retrieves data from multiple tables?", "options": ["UNION", "JOIN", "MERGE", "INTERSECT"], "answer": "JOIN"},
            {"id": "esp_mcq_3", "question": "What is Power Query used for in Excel?", "options": ["Writing macros", "Data import and transformation", "Creating pivot charts", "Building dashboards"], "answer": "Data import and transformation"},
            {"id": "esp_mcq_4", "question": "What does ETL stand for?", "options": ["Extract, Transform, Load", "Edit, Transfer, Launch", "Execute, Track, Log", "Export, Transfer, Link"], "answer": "Extract, Transform, Load"},
            {"id": "esp_mcq_5", "question": "Which SQL function concatenates strings in MySQL?", "options": ["MERGE()", "JOIN()", "CONCAT()", "COMBINE()"], "answer": "CONCAT()"},
            {"id": "esp_mcq_6", "question": "What is a fact table in data warehousing?", "options": ["A table with business metrics/measures", "A table with reference data", "A table with user information", "The largest table in a database"], "answer": "A table with business metrics/measures"},
            {"id": "esp_mcq_7", "question": "Which Excel tool allows you to run database queries?", "options": ["Power Pivot", "VLOOKUP", "Get & Transform (Power Query)", "Solver"], "answer": "Get & Transform (Power Query)"},
            {"id": "esp_mcq_8", "question": "What is a KPI in business analytics?", "options": ["Key Performance Indicator", "Key Process Input", "Known Processing Information", "Key Pivot Index"], "answer": "Key Performance Indicator"},
            {"id": "esp_mcq_9", "question": "Which SQL statement modifies existing data?", "options": ["INSERT", "UPDATE", "ALTER", "MODIFY"], "answer": "UPDATE"},
            {"id": "esp_mcq_10", "question": "What is data granularity?", "options": ["Data quality measure", "Level of detail in data", "Data storage format", "Number of data sources"], "answer": "Level of detail in data"},
        ],
        "reasoning": [
            {"id": "esp_r_1", "question": "Describe a complete data analytics workflow using SQL, Excel, and Power BI. What role does each tool play?"},
            {"id": "esp_r_2", "question": "What are the advantages and disadvantages of each tool (Excel, SQL, Power BI) for data analysis? Which situations call for which tool?"},
            {"id": "esp_r_3", "question": "Explain data warehousing concepts. How do they relate to Power BI, SQL, and Excel in an enterprise environment?"},
            {"id": "esp_r_4", "question": "Describe how you would design a sales analytics solution from raw SQL data to an executive Power BI dashboard. Include the Excel step."},
            {"id": "esp_r_5", "question": "What is data governance? Why is it important when using multiple analytics tools in an organization?"},
        ],
        "coding": [
            {"id": "esp_c_1", "question": "Write a complex SQL query that calculates monthly sales totals, running cumulative totals, and percentage of annual total for each month. Use window functions."},
            {"id": "esp_c_2", "question": "Write DAX measures for a Power BI dashboard to show: Current Month Sales, Previous Month Sales, Month-over-Month change %, and a conditional color indicator (green/red) based on growth."},
        ]
    },

    "UI/UX": {
        "mcq": [
            {"id": "uiux_mcq_1", "question": "What does UX stand for?", "options": ["User Experience", "User Extension", "Unified Exchange", "User Execution"], "answer": "User Experience"},
            {"id": "uiux_mcq_2", "question": "What is the purpose of a wireframe?", "options": ["Final visual design", "Low-fidelity structural layout of UI", "Coding framework", "Color scheme planning"], "answer": "Low-fidelity structural layout of UI"},
            {"id": "uiux_mcq_3", "question": "What is the 'F-pattern' in UI design?", "options": ["A CSS layout technique", "How users scan web pages (top-left to right)", "A Figma shortcut", "A typography rule"], "answer": "How users scan web pages (top-left to right)"},
            {"id": "uiux_mcq_4", "question": "Which usability principle is Fitts's Law related to?", "options": ["Color theory", "Target size and distance for pointing", "Typography hierarchy", "Loading performance"], "answer": "Target size and distance for pointing"},
            {"id": "uiux_mcq_5", "question": "What is a design system?", "options": ["A Figma plugin", "A collection of reusable components with design guidelines", "A prototyping tool", "A user research method"], "answer": "A collection of reusable components with design guidelines"},
            {"id": "uiux_mcq_6", "question": "What is A/B testing in UX?", "options": ["Comparing two design versions with real users", "Testing on Android and Blackberry", "A JavaScript testing framework", "Accessibility testing"], "answer": "Comparing two design versions with real users"},
            {"id": "uiux_mcq_7", "question": "What does WCAG stand for?", "options": ["Web Content Accessibility Guidelines", "World Content and Graphics Association", "Web Component Architecture Guide", "Web Creation and Animation Group"], "answer": "Web Content Accessibility Guidelines"},
            {"id": "uiux_mcq_8", "question": "What is a user persona?", "options": ["A fake user account", "A fictional representation of target user types", "A UI animation effect", "An authentication method"], "answer": "A fictional representation of target user types"},
            {"id": "uiux_mcq_9", "question": "Which color contrast ratio meets WCAG AA standard for normal text?", "options": ["2:1", "3:1", "4.5:1", "7:1"], "answer": "4.5:1"},
            {"id": "uiux_mcq_10", "question": "What is the purpose of user journey mapping?", "options": ["Track website analytics", "Visualize user experience across touchpoints", "Map database relationships", "Design navigation menus"], "answer": "Visualize user experience across touchpoints"},
        ],
        "reasoning": [
            {"id": "uiux_r_1", "question": "Explain the double diamond design process. How does it structure UX research and design phases?"},
            {"id": "uiux_r_2", "question": "What is cognitive load in UX design? How can you reduce it to improve user experience?"},
            {"id": "uiux_r_3", "question": "Describe the difference between qualitative and quantitative UX research methods. Give examples of each."},
            {"id": "uiux_r_4", "question": "What are Nielsen's 10 Usability Heuristics? Explain any 5 with examples."},
            {"id": "uiux_r_5", "question": "How would you conduct a usability test? Describe the process from planning to analyzing results."},
        ],
        "coding": [
            {"id": "uiux_c_1", "question": "Design a micro-interaction in CSS/JS: a heart button that animates when clicked (changes color, scales up briefly, shows a particle effect). Describe your design decisions."},
            {"id": "uiux_c_2", "question": "Write HTML/CSS for an accessible form with proper labels, error states, focus indicators, and ARIA attributes. The form should collect name, email, and message."},
        ]
    },

    "Digital Marketing": {
        "mcq": [
            {"id": "dm_mcq_1", "question": "What does SEO stand for?", "options": ["Social Engine Operations", "Search Engine Optimization", "Site Encoding Output", "Structured Element Organization"], "answer": "Search Engine Optimization"},
            {"id": "dm_mcq_2", "question": "What is CTR in digital marketing?", "options": ["Click-Through Rate", "Customer Transaction Ratio", "Content Transfer Rate", "Conversion Tracking Result"], "answer": "Click-Through Rate"},
            {"id": "dm_mcq_3", "question": "Which Google tool is used for website analytics?", "options": ["Google Ads", "Google Analytics", "Google Search Console", "Google Tag Manager"], "answer": "Google Analytics"},
            {"id": "dm_mcq_4", "question": "What is a landing page?", "options": ["The homepage of a website", "A dedicated page for a specific campaign/offer", "The last page users visit", "A 404 error page"], "answer": "A dedicated page for a specific campaign/offer"},
            {"id": "dm_mcq_5", "question": "What does CPC stand for in Google Ads?", "options": ["Cost Per Click", "Customer Purchase Count", "Content Per Campaign", "Click Purchase Conversion"], "answer": "Cost Per Click"},
            {"id": "dm_mcq_6", "question": "What is email marketing automation?", "options": ["Sending emails manually", "AI-generated email content", "Automated email sequences based on user behavior", "Email server management"], "answer": "Automated email sequences based on user behavior"},
            {"id": "dm_mcq_7", "question": "What is a conversion in digital marketing?", "options": ["Converting file formats", "A user completing a desired action", "Currency conversion", "Converting followers to customers only"], "answer": "A user completing a desired action"},
            {"id": "dm_mcq_8", "question": "Which social media metric measures content visibility?", "options": ["Engagement", "Reach/Impressions", "Followers", "Comments"], "answer": "Reach/Impressions"},
            {"id": "dm_mcq_9", "question": "What is remarketing/retargeting?", "options": ["Re-branding a company", "Showing ads to users who previously visited your site", "Marketing to existing customers via email", "Running the same ad campaign twice"], "answer": "Showing ads to users who previously visited your site"},
            {"id": "dm_mcq_10", "question": "What does ROAS stand for?", "options": ["Return On Advertising Spend", "Rate Of Audience Scale", "Reach Of Ad Segments", "Revenue Over Ad Scope"], "answer": "Return On Advertising Spend"},
        ],
        "reasoning": [
            {"id": "dm_r_1", "question": "Explain the difference between organic and paid digital marketing. What are the long-term advantages of each strategy?"},
            {"id": "dm_r_2", "question": "What is content marketing? How does it contribute to SEO and brand building?"},
            {"id": "dm_r_3", "question": "Describe the customer funnel (TOFU, MOFU, BOFU). What type of content and ads are appropriate at each stage?"},
            {"id": "dm_r_4", "question": "What is social proof in digital marketing? How can brands leverage it to improve conversions?"},
            {"id": "dm_r_5", "question": "Explain the importance of data analytics in digital marketing. What metrics would you track for an e-commerce campaign?"},
        ],
        "coding": [
            {"id": "dm_c_1", "question": "Write a Python script that reads a CSV of email campaign data (opens, clicks, conversions) and generates a summary report showing CTR, conversion rate, and ROI for each campaign."},
            {"id": "dm_c_2", "question": "Write HTML/CSS for a high-converting email template for a product launch. Include a header, product image placeholder, key benefits (3 bullet points), and a CTA button."},
        ]
    },

    "Data Science": {
        "mcq": [
            {"id": "ds_mcq_1", "question": "What is the purpose of train-test split?", "options": ["Speed up training", "Evaluate model on unseen data", "Reduce overfitting always", "Handle missing values"], "answer": "Evaluate model on unseen data"},
            {"id": "ds_mcq_2", "question": "What does 'overfitting' mean in machine learning?", "options": ["Model trains too slowly", "Model performs well on training data but poorly on new data", "Model has too many features", "Model accuracy is above 99%"], "answer": "Model performs well on training data but poorly on new data"},
            {"id": "ds_mcq_3", "question": "Which library is used for data manipulation in Python Data Science?", "options": ["NumPy", "Pandas", "Matplotlib", "Scikit-learn"], "answer": "Pandas"},
            {"id": "ds_mcq_4", "question": "What type of problem is predicting house prices?", "options": ["Classification", "Clustering", "Regression", "Reinforcement Learning"], "answer": "Regression"},
            {"id": "ds_mcq_5", "question": "What is the purpose of feature scaling?", "options": ["Reduce dataset size", "Bring features to same scale for better model performance", "Remove outliers", "Encode categorical data"], "answer": "Bring features to same scale for better model performance"},
            {"id": "ds_mcq_6", "question": "Which metric is appropriate for evaluating a regression model?", "options": ["Accuracy", "F1-Score", "Root Mean Square Error (RMSE)", "AUC-ROC"], "answer": "Root Mean Square Error (RMSE)"},
            {"id": "ds_mcq_7", "question": "What is a correlation coefficient?", "options": ["A measure of model accuracy", "A statistical measure of relationship between variables", "The slope of regression line", "Number of features in dataset"], "answer": "A statistical measure of relationship between variables"},
            {"id": "ds_mcq_8", "question": "What does EDA stand for?", "options": ["Extended Data Analysis", "Exploratory Data Analysis", "External Data Aggregation", "Encoded Data Assessment"], "answer": "Exploratory Data Analysis"},
            {"id": "ds_mcq_9", "question": "Which algorithm is used for classification?", "options": ["Linear Regression", "K-Means", "Logistic Regression", "PCA"], "answer": "Logistic Regression"},
            {"id": "ds_mcq_10", "question": "What is the purpose of cross-validation?", "options": ["Speed up model training", "Get a more reliable estimate of model performance", "Always improve accuracy", "Reduce feature count"], "answer": "Get a more reliable estimate of model performance"},
        ],
        "reasoning": [
            {"id": "ds_r_1", "question": "Explain the bias-variance tradeoff in machine learning. How does it relate to underfitting and overfitting?"},
            {"id": "ds_r_2", "question": "What is feature engineering? Describe 3 common feature engineering techniques with examples."},
            {"id": "ds_r_3", "question": "Explain the difference between supervised and unsupervised learning. Provide real-world examples of each."},
            {"id": "ds_r_4", "question": "What is dimensionality reduction? When would you use PCA and what information might be lost?"},
            {"id": "ds_r_5", "question": "How would you handle an imbalanced dataset in a classification problem? Describe at least 3 techniques."},
        ],
        "coding": [
            {"id": "ds_c_1", "question": "Write a Python script using pandas and scikit-learn to: load a CSV dataset, handle missing values, encode categorical columns, split into train/test sets (80/20), train a Logistic Regression model, and print accuracy score."},
            {"id": "ds_c_2", "question": "Write Python code using matplotlib/seaborn to perform EDA on a dataset: show distribution of a numerical column, correlation heatmap, and a bar chart of a categorical column."},
        ]
    },

    "Python + Data Science": {
        "mcq": [
            {"id": "pds_mcq_1", "question": "Which Python library is used for scientific computing?", "options": ["Pandas", "NumPy", "Matplotlib", "Seaborn"], "answer": "NumPy"},
            {"id": "pds_mcq_2", "question": "What does np.reshape() do?", "options": ["Change dtype", "Changes the shape of an array", "Flatten the array", "Transpose the array"], "answer": "Changes the shape of an array"},
            {"id": "pds_mcq_3", "question": "Which Python function creates a range of evenly spaced numbers?", "options": ["np.range()", "np.arange()", "np.linspace()", "Both np.arange() and np.linspace()"], "answer": "Both np.arange() and np.linspace()"},
            {"id": "pds_mcq_4", "question": "What is the output of df.isnull().sum() in pandas?", "options": ["Total rows", "Number of null values per column", "Sum of all values", "Number of columns"], "answer": "Number of null values per column"},
            {"id": "pds_mcq_5", "question": "Which matplotlib function creates a scatter plot?", "options": ["plt.bar()", "plt.line()", "plt.scatter()", "plt.dots()"], "answer": "plt.scatter()"},
            {"id": "pds_mcq_6", "question": "What is the purpose of StandardScaler in scikit-learn?", "options": ["Scale values to [0,1] range", "Standardize features to mean=0, std=1", "Remove outliers", "Encode categories"], "answer": "Standardize features to mean=0, std=1"},
            {"id": "pds_mcq_7", "question": "What does df.merge() do in pandas?", "options": ["Append rows", "Combine DataFrames on common columns/keys", "Split DataFrame", "Sort columns"], "answer": "Combine DataFrames on common columns/keys"},
            {"id": "pds_mcq_8", "question": "Which Python library provides Jupyter notebooks?", "options": ["Anaconda (contains Jupyter)", "PyCharm", "VS Code", "IDLE"], "answer": "Anaconda (contains Jupyter)"},
            {"id": "pds_mcq_9", "question": "What is the purpose of one-hot encoding?", "options": ["Normalize numerical data", "Convert categorical variables to binary columns", "Remove missing values", "Reduce dimensions"], "answer": "Convert categorical variables to binary columns"},
            {"id": "pds_mcq_10", "question": "Which scikit-learn class splits data into train and test sets?", "options": ["DataSplitter", "train_test_split", "ModelSplit", "CrossValidator"], "answer": "train_test_split"},
        ],
        "reasoning": [
            {"id": "pds_r_1", "question": "Explain the Python data science stack. How do NumPy, Pandas, Matplotlib, and Scikit-learn work together?"},
            {"id": "pds_r_2", "question": "What is a pandas DataFrame? How does it differ from a NumPy array and when would you use each?"},
            {"id": "pds_r_3", "question": "Explain data preprocessing. What steps are typically involved before training a machine learning model?"},
            {"id": "pds_r_4", "question": "What is the purpose of data visualization in data science? Describe when to use scatter plots, histograms, and heatmaps."},
            {"id": "pds_r_5", "question": "Explain the concept of feature importance. How can it help improve a machine learning model?"},
        ],
        "coding": [
            {"id": "pds_c_1", "question": "Write a Python function that takes a pandas DataFrame and returns: count of missing values per column, percentage of missing values, and a cleaned DataFrame with missing values filled (median for numeric, mode for categorical)."},
            {"id": "pds_c_2", "question": "Write Python code to train a Random Forest classifier on the iris dataset, display feature importances as a bar chart, and output a classification report."},
        ]
    },

    "AI": {
        "mcq": [
            {"id": "ai_mcq_1", "question": "What is a neural network?", "options": ["A type of database", "A system inspired by the human brain for pattern recognition", "A network security protocol", "A Python library"], "answer": "A system inspired by the human brain for pattern recognition"},
            {"id": "ai_mcq_2", "question": "What does NLP stand for?", "options": ["Natural Language Processing", "Network Layer Protocol", "Neural Learning Platform", "Node Logic Programming"], "answer": "Natural Language Processing"},
            {"id": "ai_mcq_3", "question": "Which Python library is most popular for deep learning?", "options": ["Scikit-learn", "TensorFlow/Keras", "Pandas", "NumPy"], "answer": "TensorFlow/Keras"},
            {"id": "ai_mcq_4", "question": "What is an activation function in neural networks?", "options": ["A training algorithm", "A function that introduces non-linearity to neuron output", "A data preprocessing step", "The learning rate"], "answer": "A function that introduces non-linearity to neuron output"},
            {"id": "ai_mcq_5", "question": "What is transfer learning?", "options": ["Moving models between computers", "Using a pre-trained model on a new related task", "Transferring data between databases", "A neural network optimization technique"], "answer": "Using a pre-trained model on a new related task"},
            {"id": "ai_mcq_6", "question": "What is a Generative Adversarial Network (GAN)?", "options": ["A type of recurrent network", "Two networks competing to generate realistic data", "A reinforcement learning algorithm", "A classification model"], "answer": "Two networks competing to generate realistic data"},
            {"id": "ai_mcq_7", "question": "Which AI technique is used for playing games like Chess?", "options": ["Supervised Learning", "NLP", "Reinforcement Learning", "Computer Vision"], "answer": "Reinforcement Learning"},
            {"id": "ai_mcq_8", "question": "What is the vanishing gradient problem?", "options": ["When model accuracy is zero", "When gradients become extremely small during backpropagation", "When the model loses weights", "When training data disappears"], "answer": "When gradients become extremely small during backpropagation"},
            {"id": "ai_mcq_9", "question": "What is a Transformer architecture primarily used for?", "options": ["Image classification", "Sequence-to-sequence tasks and NLP", "Reinforcement learning", "K-Means clustering"], "answer": "Sequence-to-sequence tasks and NLP"},
            {"id": "ai_mcq_10", "question": "What is the purpose of dropout in neural networks?", "options": ["Speed up training", "Prevent overfitting by randomly deactivating neurons", "Reduce model size", "Initialize weights"], "answer": "Prevent overfitting by randomly deactivating neurons"},
        ],
        "reasoning": [
            {"id": "ai_r_1", "question": "Explain the difference between narrow AI and general AI. Where does current AI technology stand?"},
            {"id": "ai_r_2", "question": "What is backpropagation? Explain how it works and why it is essential for training neural networks."},
            {"id": "ai_r_3", "question": "Explain the concept of attention mechanism in transformers. How did it improve upon traditional RNN-based NLP models?"},
            {"id": "ai_r_4", "question": "What are the ethical considerations in AI development? Discuss bias, fairness, and accountability."},
            {"id": "ai_r_5", "question": "Explain the difference between CNN (Convolutional Neural Networks) and RNN (Recurrent Neural Networks). What tasks is each suited for?"},
        ],
        "coding": [
            {"id": "ai_c_1", "question": "Write Python code using Keras to build a simple neural network with 2 hidden layers to classify the MNIST digit dataset. Include model compilation, training, and evaluation."},
            {"id": "ai_c_2", "question": "Write a Python function that uses the Hugging Face transformers library to perform sentiment analysis on a list of text inputs and returns the sentiment label and confidence score."},
        ]
    },

    "Python + DS + ML": {
        "mcq": [
            {"id": "pdsml_mcq_1", "question": "What is the difference between Deep Learning and Machine Learning?", "options": ["No difference", "Deep learning uses multi-layer neural networks; ML includes broader algorithms", "ML uses more data", "Deep learning is only for images"], "answer": "Deep learning uses multi-layer neural networks; ML includes broader algorithms"},
            {"id": "pdsml_mcq_2", "question": "Which algorithm is used for unsupervised clustering?", "options": ["Linear Regression", "Decision Tree", "K-Means", "Logistic Regression"], "answer": "K-Means"},
            {"id": "pdsml_mcq_3", "question": "What is gradient descent?", "options": ["A data preprocessing step", "An optimization algorithm to minimize loss function", "A type of neural network", "A feature selection method"], "answer": "An optimization algorithm to minimize loss function"},
            {"id": "pdsml_mcq_4", "question": "What is the 'curse of dimensionality'?", "options": ["Too many records", "Problems arising from having too many features in a dataset", "Too many model parameters", "Slow training due to large datasets"], "answer": "Problems arising from having too many features in a dataset"},
            {"id": "pdsml_mcq_5", "question": "What is ensemble learning?", "options": ["Training one powerful model", "Combining multiple models to improve predictions", "Using music data for training", "Ensembles of datasets"], "answer": "Combining multiple models to improve predictions"},
            {"id": "pdsml_mcq_6", "question": "What does LSTM stand for?", "options": ["Long Short-Term Memory", "Large Scale Training Model", "Linear Statistical Transfer Method", "Layered Sequence Training Model"], "answer": "Long Short-Term Memory"},
            {"id": "pdsml_mcq_7", "question": "What is the purpose of regularization in ML?", "options": ["Speed up training", "Prevent overfitting by adding penalty to model complexity", "Increase model accuracy", "Clean training data"], "answer": "Prevent overfitting by adding penalty to model complexity"},
            {"id": "pdsml_mcq_8", "question": "What is hyperparameter tuning?", "options": ["Adjusting model weights during training", "Finding optimal configuration settings before training", "Reducing dataset size", "Scaling features"], "answer": "Finding optimal configuration settings before training"},
            {"id": "pdsml_mcq_9", "question": "Which evaluation metric is used for imbalanced classification problems?", "options": ["Accuracy", "Mean Squared Error", "F1-Score or AUC-ROC", "R-squared"], "answer": "F1-Score or AUC-ROC"},
            {"id": "pdsml_mcq_10", "question": "What is the purpose of a confusion matrix?", "options": ["Visualize training loss", "Show performance breakdown: TP, FP, TN, FN", "Display feature correlations", "Summarize dataset statistics"], "answer": "Show performance breakdown: TP, FP, TN, FN"},
        ],
        "reasoning": [
            {"id": "pdsml_r_1", "question": "Explain Random Forest. How does it work and why does it outperform individual Decision Trees?"},
            {"id": "pdsml_r_2", "question": "What is the difference between bagging and boosting in ensemble methods? Give examples of algorithms using each."},
            {"id": "pdsml_r_3", "question": "Describe the end-to-end machine learning pipeline from problem definition to model deployment."},
            {"id": "pdsml_r_4", "question": "What is model explainability? Why is it important and what techniques (like SHAP or LIME) help achieve it?"},
            {"id": "pdsml_r_5", "question": "Explain time series forecasting. What makes it different from regular regression and what models are typically used?"},
        ],
        "coding": [
            {"id": "pdsml_c_1", "question": "Write a complete Python ML pipeline: load dataset, preprocess (handle nulls, encode, scale), train both a Random Forest and XGBoost classifier, compare their accuracy, precision, recall, and F1 scores."},
            {"id": "pdsml_c_2", "question": "Write Python code to perform hyperparameter tuning using GridSearchCV for a Support Vector Machine (SVM) on a dataset. Print the best parameters and best cross-validation score."},
        ]
    },
}
