# IS 3020 Final Project

## Student and Project Information

- Student name: Joseph Mozie
- GitHub username: jmozie5
- Project title: Secure Password Manager
- Application purpose: My application is a Secure Password Manager built in Python that helps users organize and manage their login information for different websites and apps. Users can add, search, update, and delete account information, and all data will be saved in a CSV file so it can be accessed later. The application will also include a basic password strength checker to encourage users to create stronger passwords.

## How to Run the Application

Open the project in PyCharm.
Run main.py.
Use the menu options to manage account information.

## Major Features

- Add new accounts
- View all saved accounts
- Search for an account by website
- Update account passwords
- Delete accounts
- Password strength validation
- CSV file storage

## Python Concepts Used

This application uses functions to organize the code into smaller tasks. Lists and dictionaries are used to store account information while the program is running. Loops keep the menu active until the user exits, and conditionals control program decisions. The program also uses try/except to handle missing files and the csv module to save and load account information.

## Data Files

The project uses one CSV file named `accounts.csv`.

Each record contains:
- Website
- Username
- Password
## Testing Summary

 I tested every menu option to make sure the application worked correctly. I verified that users can add, search, update, display, and delete accounts. I also tested weak passwords, invalid menu choices, and confirmed that account information is saved correctly after exiting the program.

## AI Use

AI was used to help improve the overall structure of the program, provide suggestions for organizing functions, and assist with documentation. All code was reviewed, tested, and modified as needed before submission.