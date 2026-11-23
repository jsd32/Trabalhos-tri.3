-------• WELCOME TO READ ME •-------

Before you start playing, we need to do a quick installation of the required libraries, so please follow the steps below:

1. Press the windows key and type "cmd" or "terminal" (depending on whether your computer is in portuguese or in english), then hit enter.
2. Copy and paste the following line on the terminal:

    pip install pygame-ce


And that should be it! Now just run main.py using python and have fun ^^ <3
(And give me some feedback, would you? hehe)



------ !! TROUBLESHOOTING: !! ------

If you've run into any error, don't worry, we've prepared for this (python can be a bit troublesome sometimes), so try these:

→ Make sure you have python installed and updated in your computer already. If you didn't, get it and try again.
→ Make sure that pip is also updated (run "py -m pip install --upgrade pip" or "pip install --upgrade pip" to update it).
→ Lastly, you can also try and install the regular pygame version ("pip install pygame") instead of pygame-ce

If the problem persists after those, feel free to either do a little bit of research or contact me! I'll try to help however I can :D

------ DATABASE, RANKING AND LOGGING ------

The game creates scores.db automatically the first time it runs. Completed scores
can be stored with database.save_score(player_name, score, difficulty). The ranking
is available from the title screen by pressing R; press ESC or ENTER to return.

Runtime errors and asset-loading failures are recorded in error.log. Both files are
created in the same folder as main.py when needed.

IMPORTANT FOR THE FINAL GAME FLOW:
When the player completes Day 5, ask for their name and call:

    self.submit_final_score(player_name, final_score, difficulty)

The current project does not yet have a completed five-day/game-over flow, so this
method is provided as the integration point rather than saving a placeholder score.
The difficulty value currently defaults to "Not selected" until difficulty selection
is implemented.
