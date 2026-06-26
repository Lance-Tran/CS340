# CS-340 Project Two: Grazioso Salvare Animal Shelter Dashboard
The first part will be a reflection on the work I've done throughout this course. The rest is a usual README.

## Project reflection
How do you write programs that are maintainable, readable, and adaptable? Especially consider your work on the CRUD Python module from Project One, which you used to connect the dashboard widgets to the database in Project Two. What were the advantages of working in this way? How else could you use this CRUD Python module in the future?

How do you approach a problem as a computer scientist? Consider how you approached the database or dashboard requirements that Grazioso Salvare requested. How did your approach to this project differ from previous assignments in other courses? What techniques or strategies would you use in the future to create databases to meet other client requests?

What do computer scientists do, and why does it matter? How would your work on this type of project help a company, like Grazioso Salvare, to do their work better?

## README

### 1. Project Motivation & Client Challenge
This project provides an interactive data dashboard tailored for Grazioso Salvare, an international search-and-rescue dog training organization. The shelter required an efficient mechanism to filter and identify rescue-eligible dogs from a massive database of animal shelter records. 

By building this application, we successfully bridged the gap between a raw MongoDB database and a human-operated front-end interface, allowing rescue operators to source specific dog breeds under strict demographic criteria (age, sex, training categories) efficiently.

### 2. Technical Decisions & Justification

#### MongoDB (The Model)
* **Why MongoDB?** 
MongoDB is a non-relational database. The data handled through animal shelter records are often unstructured or semi-structured, which contrasts with SQL databases that require a rigid relational schema. Document-based tracking allows fields to vary between records (such as tracking unique rescue details for some animals but not others) without breaking the database or requiring expensive schema migrations.

* **CRUD Functionality:** 
CRUD functionality is the crux of the database interaction. Wrapping these operations inside a custom Python class (`AnimalShelter`) separates database connection logic and credentials from the front-end presentation layers, making the data easier to maintain and manipulate. This layer provides a natural boundary for adding security features (like environment variable encryption or role-based access controls) in real-world deployments, even if a direct connection string is utilized for this environment.

#### Dash & Plotly (The View and Controller)
* **Dash Components:** 
Dash allows Python developers to build complex analytical web applications without touching modern JavaScript frameworks.
* **Data Flow & Responsive Layout:** 
By utilizing decorators (`@app.callback`), the application reads state changes from interactive radio options and viewport selections natively. It updates dataframes dynamically to prevent full-page browser reloads, maximizing transactional efficiency.

### 3. Reflection Questions

#### Write a brief reflection on the development process:
* **How do you write programs that are maintainable, readable, and adaptable?**
  * *I try to write my programs incrementally, with strong modular capability. I understood modularity as soon as I reached a point where my CRUD_Python_Module.py stopped needing to be edited, it reached peak functionality given the needs for the project. I also tried to keep in mind the concept of MVC and CRUD. Clear and concise comments were important to me. This is useful when providing the project in a collaborative environment such as on Github. This also means that if I need help on a specific part of a closed-source program, I can only reveal as much as necessary to solve the problem.*

* **How do you approach a software development problem as a professional software engineer?**
  * *Like mentioned above, I try to keep in mind MVC and CRUD is a model that makes up the M in MVC and determines the actions that the model can take. V handles the view and changes it according to the data received. C are the controllers that actively listen to inputs and relays it in the form of actionable tasks for the View. If I approach the project with a specific model and actions in mind then the rest fall into place as conseqeunce of that.*

* **What is your role as a computer scientist, and how does this project look forward to your future career goals?**
  * * My role as a computer scientist is fundamentally a problem solver, an optimiser. I should come up with ways to apply code that is faster, more scalable, or more efficient. This project furthers my career goals by challenging me to bridge the gap between theoretical data management and full-stack execution. Applying optimization principles—like handling data transitions with Pandas and structuring code via the MVC pattern—gives me the practical experience needed to design efficient, high-performance computing solutions in my future career.

## 4. Getting Started & Installation Guide
To run this dashboard locally, ensure your environment satisfies the dependencies listed below:

1. Clone or download this project workspace directory.
2. Ensure you have a running MongoDB instance containing the Austin Animal Center (AAC) dataset.
3. Install required Python packages:
   ```bash
   pip install jupyter_dash dash_leaflet dash plotly pandas numpy matplotlib
Open the Jupyter Notebook environment and open the Dashboard.ipynb file.

Verify your database connection credentials inside your local CRUD_Python_Module.py and run the server code blocks.

Open your browser and navigate to the local host address provided in the output log (default is usually http://127.0.0.1:8050/) to interact with the dashboard.
