# FIT3077 Repository

### Sprint 1 Google Docs Link:
https://docs.google.com/document/d/16rMZln8OkoXjhovJJ52FDqiuZdiBGnILFR8g2vyBM_k/edit?usp=sharing

Access is limited to team members at the moment. Please reach out if you require access. Thank you.

### Sprint 2 Google Docs Link:
https://docs.google.com/document/d/1-dGMBC-lF166xJY0JPIvn7BT5XWMJyDZtOiLYUlJ8TU/edit?usp=sharing

As before, the above link only provides access to team members but this can be remedied if necessary.

## Organisation of the Repository

Within this repository, the first folder 'prototypes' contains the code for the prototypes for some basic functionality, implemented using python and tkinter, generated during Sprint 1.

In the 'Sprint 1' subdirectory, there are two further subdirectories, each aptly named, with version history for the domain model and version history for the shared Google Doc included.

Then, the 'Sprint 2' subdirectory contains the work completed during Sprint 2. This includes:
- The subdirectory 'Google_Docs_Versions', which contains different versions of the shared Google Doc for Sprint 2.
- The subdirectory 'Sequence_Diagrams', which contains the different sequence diagrams created for the five key functionality outlined for Sprint 2.
- A 'src' subdirectory, which contains all of the source code required to generate the current minimum viable product. Within this, there are further subdirectories, based on relationships between the different classes, including:
    - 'Aesthetics', containing PlayerShape and a colours file, which are used to generate the player shapes and contain colours used throughout the game respectively.
    - 'Behaviour', which has the Build and Move classes.
    - 'Conditions', containing the code for checking losing and winning conditions.
    - 'GodCards', which contains the abstract and concrete implementations of the god cards. 
    - 'Towers', containing the Block, Dome and Tower classes, used for building towers within the game.
    - Outside of these subdirectories, other classes are inlcuded, to represent other various elements of the game.
- A 'UML' subdirectory, containing version history of the created UML diagram.

Within the repository, a README.md file (this file) is also included, to help with navigation.