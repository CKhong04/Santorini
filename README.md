# FIT3077 Repository

## Description
This FIT3077 Repository contains the source code to create a working implementation of the Santorini board game. It also includes the artefacts used to help the design process (including reflection) for this project.

### Sprint 1 Google Docs Link:
https://docs.google.com/document/d/16rMZln8OkoXjhovJJ52FDqiuZdiBGnILFR8g2vyBM_k/edit?usp=sharing

Access is limited to team members at the moment. Please reach out if you require access. Thank you.

### Sprint 2 Google Docs Link:
https://docs.google.com/document/d/1-dGMBC-lF166xJY0JPIvn7BT5XWMJyDZtOiLYUlJ8TU/edit?usp=sharing

As before, the above link only provides access to team members but this can be remedied if necessary.

### Sprint 3 Word Link:
https://monashuni-my.sharepoint.com/:w:/r/personal/ckho0027_student_monash_edu/Documents/Y4,%20S1/3077/Sprint%203.docx?d=w22f4aac14fed4e2a9d9ee7989bf2bd1c&csf=1&web=1&e=fVnOXo

Currently, no access is provided for this word document outside of myself. For access, please request.

## Installation
Please note, to run the source code as it appears within this repository, a Python environment must be installed. There are additional requirements, all of which can be installed using 

    pip install <<package_to_install>>

### Requirements
- __tkinter__ (default library, which should be included in the Python environment. However, it may need to be installed separately)
- __tkmacosx__ for the buttons which change colour in the game

## Organisation of the Repository

Within this repository, the first folder 'prototypes' contains the code for the prototypes for some basic functionality, implemented using python and tkinter, generated during Sprint 1. It also includes a prototype of what would become the 'Timer' class in Sprint 3.

In the 'Sprint 1' subdirectory, there are two further subdirectories, each aptly named, with version history for the domain model and version history for the shared Google Doc included.

Then, the 'Sprint 2' subdirectory contains the work completed during Sprint 2. This includes:
- The subdirectory 'Google_Docs_Versions', which contains different versions of the shared Google Doc for Sprint 2.
- The subdirectory 'Sequence_Diagrams', which contains the different sequence diagrams created for the five key functionality outlined for Sprint 2.
- A 'UML' subdirectory, containing version history of the created UML diagram.

The 'Sprint 3' subdirectory includes version history for the artefacts created to support Sprint 3, including:
- The Class Responsibility Cards in the 'CRC' subdirectory.
- 'Docs_Versions', which includes the reflections and design rationales, as well as the version history for the complete document.
- 'UML', which includes the version history of the UML. It also contains the class diagrams split into the three extensions, which was created from the final version of the overall class diagram.

A 'src' subdirectory is also included, which contains all of the source code required to generate the completed Santorini game. Within this, there are further subdirectories, based on relationships between the different classes, including:
- 'Actions', which has two further subdirectories:
    - 'BuildActions', with the abstract class BuildAction and the concrete DemeterBuildAction, NormalBuildAction and TutorialBuildAction classes.
    - 'MoveActions', with the abstract MoveAction class, the concrete classes ArtemisMoveAction, NormalMoveAction, TritonMoveAction and TutorialBuildAction.
    - The abstract Action class, the basis for MoveAction and BuildAction is also included.
- 'Aesthetics', containing PlayerShape and a colours file, which are used to generate the player shapes and contain colours and fonts used throughout the game respectively.
- 'Conditions', containing the code for checking losing and winning conditions.
- 'Extensions', where the Timer and Tutorial classes reside, representing two extensions to the original game by the addition of a ticking timer (Timer) and a tutorial mode for new players (Tutorial).
- 'GodCards', which contains the abstract and concrete implementations of the god cards. 
- 'Towers', containing the Block, Dome and Tower classes, used for building towers within the game.
- Outside of these subdirectories, other classes are included, to represent other various elements and extensions of the game. These include the classes which represent the Player and their Workers and classes which govern visual elements and their implementation (GameBoard and Coordinate), with SantoriniGame as the file which is run to begin the game.

Within the repository, a README.md file (this file) is also included, to help with navigation.

### Authors
- Carissa Khong, ckho0027@student.monash.edu
- Chaitsee Mankad, cman0030@student.monash.edu
- De-Arne Baker, dbak0009@student.monash.edu