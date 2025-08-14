NOTES:
Player in python game:
_ Module: each .py file is a module  -> separating code into modules like separate a book into chapters
  => easy to search, reuseable and maintain, and make the testing case happier

_ Game loop (game programming pattern): run continuously during gameplay -> it track the passage of time to control the rate of gameplay
    + Each of the game loop called a tick or frame.The speed of the loop-measure in frames per second (FPS) -> affect how smooth the gameplay (high FPS == smoother gameplay)
    + The frame rate depends on 2 things: 
        -> how much work does per frame? (graphic, physics,...) 
        -> How fast the computer hardware is? (CPU, GPU,...)

and the simple Game loop has 3 steps: 
    1. Check for player inputs
    2. Update the game world
    3. Draw the game to the screen
-> but sometime need to add the time bonus after 3 step to makes sure the game doesn't run too fast if it processes a frame quickly

_ Delta time (Δtime- dt): represent the time elapsed between the current frame and previous frame
(pygame.clock.tick()-> return to milliseconds since last call)

_Using the Group to hold and manages multi game objects![alt text](image.png)
_Collisions detection