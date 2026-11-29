<!--
Recording guide source. Edit the wording here; the site rebuilds on push.

  # Heading            -> a top-level tab
  # Heading {subtabs}  -> a tab whose "## headings" become sub-tabs
  ## / ###             -> sections inside a tab
  - [ ] item           -> tick-box (remembered in this browser)
  - Say: ... / Do: ... -> coloured script prompts
  > text               -> callout
  ```fences```         -> code with a Copy button
  @include path        -> inserts a file from this repo as a code block
-->

# Setup

> Tonight: about 30 minutes. Do the **two-minute test** at the bottom before you go to bed.

## Tonight checklist
- [ ] Pocket 3 charged, **its own SD card in**, set to 1080p / 30fps
- [ ] PodMic USB plugged into the Mac, mic stand or arm positioned about a fist from your mouth
- [ ] Mac: Do Not Disturb on, notifications off, Slack/Mail/Messages closed
- [ ] Browser: only the GitHub tab you need, bookmarks bar hidden, signed in to GitHub
- [ ] Terminal: font size big (20pt+), short prompt, dark theme, window sized for the screen region
- [ ] `git config --global user.name` and `user.email` set (see Code tab)
- [ ] Throwaway repo push tested, so you know GitHub auth works
- [ ] Water, phone on silent, door shut

## Equipment and connections
- **Osmo Pocket 3** records to its own SD card. Face only, no cable to the Mac. 1080p at 30fps is plenty.
- **RØDE PodMic USB** plugs into the Mac. This is the audio you will actually use.
- **QuickTime** records the screen and takes its audio from the PodMic.
- Pocket 3 also records its own audio. That is a backup, and also what lets the edit line up the two files.

## Mac, screen and terminal
- System Settings → Notifications → Do Not Disturb on
- Hide the Dock, clear the Desktop, plain wallpaper
- Terminal font 20pt+ and `PROMPT='%1~ %# '` so the prompt shows just the folder
- Make the browser window the same size as the terminal region so you are not resizing on camera

## QuickTime screen recording
- File → New Screen Recording
- Options → Microphone → **RØDE PodMic USB**
- Options → Show Mouse Clicks in Recording: on
- Drag a region that covers the terminal and browser. Keep the same region for the whole video.
- Stop with the menu-bar button, or **Cmd+Ctrl+Esc**

## Two-minute test
- [ ] Start both recordings. **Clap once** in view of the Pocket 3.
- [ ] Say "Test, block A, take one." Type a couple of commands. Say "retake", pause 3 seconds, say a line again.
- [ ] Stop. Check: face in frame, PodMic is the audio on the screen recording, text readable at 50% size, the clap is visible and audible in both files.

# Recording {subtabs}

## Start here

### How each block works
- Three blocks: **A** 0:00–9:30, **B** 9:30–20:00, **C** 20:00–30:00. Each is its own pair of recordings (face + screen).
- At the start of each block: start both recordings, **clap once**, then say the slate: "Block B, take one."
- Stop both between blocks. Take a breath. Reset the demo with the script (Block B and C have one).

### Retakes
- Make a mistake? Say the word **"retake"**, pause for **3 seconds**, and say the line again. Carry on.
- The edit script finds "retake" in the transcript and cuts the bad bit.
- Typing mistakes on screen are different. Don't keep going. Say "retake", reset the file or command, and do that step again.
- Don't aim for perfect. Aim for conversational. A small stumble is fine and sounds human.

### The feel
- Relaxed podcast. Like explaining it to a colleague who already uses AI all day.
- The bullets below are prompts, not a script. Say it your way.
- Budget 30–60 minutes afterwards to review the cut.

### Slides
- Deck for this video: [open the slides](../). Slides 4, 5 and 7 are the three you need in the mental model.

## Block A

> 0:00–9:30 · Hook, mental model, first repo

### Hook (0:00–1:30)
- Say: [your intro]
- Say: everyone here already uses AI to write code
- Say: it can change ten files in a minute, and that is brilliant until you want to know what it changed, or go back
- Say: Git is the answer. About ten commands and you're covered
- Say: this isn't a deep dive. Just the basics, so you feel safe letting AI loose

### Mental model (1:30–4:30)
- Do: show [slide 4](../#4) (Git vs GitHub)
- Say: Git is the tool on your machine. It keeps the history. GitHub is the website where you share it
- Do: show [slide 5](../#5) (four ideas)
- Say: four ideas. A commit is a snapshot. A branch is a safe copy to try things on. Staging is the waiting room, you choose what goes in the snapshot. A remote is the copy on GitHub
- Do: show [slide 7](../#7) (the flow)
- Say: branch, commit, pull request, review, merge. That's the whole loop, and we'll do it for real

### First repo (4:30–9:30)
- Do: `mkdir git-basics-demo && cd git-basics-demo` then `git init -b main`
- Say: that created a hidden `.git` folder. That's the memory. Delete it and the history is gone
- Do: `ls -a`, then `git status`
- Say: `status` is the command you'll use most. Whenever you're unsure, run it
- Do: create `pancakes.md` (command in the Code tab). `git status` again
- Say: Git sees it but isn't tracking it yet
- Do: `git add pancakes.md`, `git status`
- Say: now it's in the waiting room. Staged, not saved
- Do: `git commit -m "Add pancake recipe"`
- Say: message says what and why, short and plain
- Do: change `2 eggs` to `3 eggs`, then `git diff`
- Say: `diff` shows what changed. Handy when AI has touched things
- Do: `git commit -am "Use 3 eggs"`, then `git log --oneline`
- Say: that's your history. Two snapshots

> End of Block A. Stop both recordings. Then run `scripts/start-block-b.sh` if your demo folder needs resetting.

## Block B

> 9:30–20:00 · Branches, undo and safety

### Start
- Do: clap, slate "Block B, take one"
- Say: quick catch-up, we have a repo with two commits

### Branches (9:30–15:00)
- Do: `git switch -c add-toppings`
- Say: a branch is a safe copy. This is where AI experiments should live
- Do: add the Toppings section (Code tab), `git commit -am "Add toppings"`
- Do: `git switch main`, show the toppings are gone. `git switch add-toppings`, they're back. Then `git switch main`
- Say: same folder, different version of reality
- Do: `git merge --no-ff add-toppings -m "Merge add-toppings"`
- Say: `--no-ff` keeps a visible merge commit, which makes the history easy to read
- Do: `git log --oneline --graph --all`
- Say: there's the branch coming off and joining back
- Do: `git branch -d add-toppings`
- Say: tidy up. The work is in main now

### Undo and safety (15:00–20:00)
- Do: delete the milk line, `git diff`
- Say: oops, didn't mean to. Nothing is committed so it's easy
- Do: `git add pancakes.md`, `git status`, then `git restore --staged pancakes.md`
- Say: `restore --staged` takes it back out of the waiting room
- Do: `git restore pancakes.md`
- Say: and `restore` throws away the edit. Careful: that one can't be undone
- Do: change `3 eggs` to `156 eggs`, `git commit -am "Oops"`
- Say: AI got a bit enthusiastic with the eggs
- Do: `git revert --no-edit HEAD`, then `git log --oneline`
- Say: `revert` doesn't rewrite history, it adds a new commit that undoes the old one. Safe on shared work
- Say: (aside, demo repo only) `git reset --hard HEAD~1` really does remove it
- Do: `git reflog`, then `git reset --hard HEAD@{1}`
- Say: and even that isn't the end. `reflog` remembers where you were. It's the safety net

> End of Block B. Stop both recordings. Run `scripts/start-block-c.sh` if you need to rebuild the state for Block C.

## Block C

> 20:00–30:00 · GitHub and pull requests, habits, recap

### Start
- Do: clap, slate "Block C, take one"
- Say: so far everything's been on my machine. Now let's share it
- Do: before recording, delete or rename any old `git-basics-demo` repo on GitHub

### GitHub and PRs (20:00–25:00)
- Do: on GitHub, create a **public** repo `git-basics-demo`, no README
- Do: `git remote add origin https://github.com/guyroberts21/git-basics-demo.git`, `git remote -v`
- Do: `git push -u origin main`
- Say: that sends the history up. `-u` links the two so later it's just `git push`
- Do: `git switch -c update-servings`, change `Serves: 4` to `Serves: 6`, `git commit -am "Update servings"`
- Do: `git push -u origin update-servings`
- Do: in the browser, click Compare & pull request, show **Files changed**, then Merge pull request
- Say: a pull request is a proposal. Someone reviews it, then it goes in. With AI-written code, this is your checkpoint
- Do: `git switch main`, `git pull`, `git branch -d update-servings`
- Say: pull brings the merge back down to your machine

### Good habits (25:00–28:30)
- Do: make two edits far apart: an ingredient near the top, and a line at the very end
- Do: `git add -p`, answer `y` then `n`. If hunks are grouped, `s` splits them
- Say: you choose exactly what goes in. Great for tidying up an AI's big change into sensible commits
- Do: `git diff --staged`, commit, then commit the second edit separately
- Say: small commits, clear messages
- Do: `touch .env`, `git status`
- Say: never commit secrets. Tell Git to ignore them
- Do: `printf '.env\n.DS_Store\n' > .gitignore`, `git status`, `git add .gitignore`, `git commit -m "Add .gitignore"`
- Say: where next: reviewing PRs, protected branches, and tests. Another video

### Recap (28:30–30:00)
- Say: the ten commands: `init`, `status`, `add`, `commit`, `diff`, `log`, `switch`, `merge`, `restore`, `revert`, plus `push` and `pull`
- Say: one thing to try this week: next time AI changes your code, put it on a branch first
- Say: thanks for watching

## If it goes wrong
- **Terminal typo that breaks the demo:** say "retake", then run `scripts/start-block-b.sh` or `start-block-c.sh` to put things back
- **Push rejected or repo already exists:** delete or rename the repo on GitHub, then re-run
- **`git branch -d` complains it isn't merged:** you squash-merged. Use **Merge pull request** (a merge commit) instead
- **Heard a click or clap missing:** clap again, say "sync clap", carry on
- **Forgot your place:** pause, look at the Say/Do bullets, say "retake" and restart the section

# Code

> Everything you need to copy. Click **Copy** on any block.

## One-time setup
```bash
git config --global user.name "Your Name"
git config --global user.email "you@example.com"
git config --global init.defaultBranch main
```

## Block A
```bash
mkdir git-basics-demo && cd git-basics-demo
git init -b main
ls -a
git status
```

The recipe (this command creates `pancakes.md`):
```bash
cat > pancakes.md <<'RECIPE'
# Pancakes
Serves: 4

## Ingredients
- 200g flour
- 2 eggs
- 300ml milk
- Pinch of salt

## Method
1. Whisk everything into a smooth batter.
2. Rest for 10 minutes.
3. Cook in a hot pan, about 1 minute each side.
RECIPE
```

```bash
git status
git add pancakes.md
git status
git commit -m "Add pancake recipe"
```

Change `2 eggs` to `3 eggs`:
```bash
perl -pi -e 's/2 eggs/3 eggs/' pancakes.md
git diff
git commit -am "Use 3 eggs"
git log --oneline
```

## Block B
Branches:
```bash
git switch -c add-toppings
printf '\n## Toppings\n- Lemon\n- Sugar\n' >> pancakes.md
git commit -am "Add toppings"
git switch main
git switch add-toppings
git switch main
git merge --no-ff add-toppings -m "Merge add-toppings"
git log --oneline --graph --all
git branch -d add-toppings
```

Undo:
```bash
perl -ni -e 'print unless /milk/' pancakes.md
git diff
git add pancakes.md
git status
git restore --staged pancakes.md
git restore pancakes.md
perl -pi -e 's/3 eggs/156 eggs/' pancakes.md
git commit -am "Oops"
git revert --no-edit HEAD
git log --oneline
```

Advanced aside (demo repo only):
```bash
git reset --hard HEAD~1
git reflog
git reset --hard 'HEAD@{1}'
```

## Block C
```bash
git remote add origin https://github.com/guyroberts21/git-basics-demo.git
git remote -v
git push -u origin main
git switch -c update-servings
perl -pi -e 's/Serves: 4/Serves: 6/' pancakes.md
git commit -am "Update servings"
git push -u origin update-servings
# browser: Compare & pull request -> Files changed -> Merge pull request
git switch main
git pull
git branch -d update-servings
```

Good habits:
```bash
perl -pi -e 's/- 3 eggs/- 3 large eggs/' pancakes.md
printf '\nEnjoy with lemon.\n' >> pancakes.md
git add -p
git diff --staged
git commit -m "Specify large eggs"
git commit -am "Add serving suggestion"
```

```bash
touch .env
git status
printf '.env\n.DS_Store\n' > .gitignore
git status
git add .gitignore
git commit -m "Add .gitignore"
```

## Reset scripts
Rebuilds the demo as it stands at the end of Block A:

@include scripts/start-block-b.sh

Rebuilds the demo as it stands at the end of Block B:

@include scripts/start-block-c.sh

# Editing

## Plan
- You will have, per block: a face video from the Pocket 3, and a screen video from QuickTime with the PodMic audio.
- Claude Code does the donkey work with ffmpeg and a Whisper transcript. You review the result.
- Budget 30–60 minutes to watch the cut and fix anything.

## What the edit does
- Lines up face and screen using the clap
- Cuts out every "retake" and the bad take before it
- Trims long pauses
- Puts your face in a circular bubble that appears and disappears
- Normalises loudness to about -14 LUFS
- Joins Blocks A, B and C into one video

## Copy to your computer
- Put each block's files in a folder, for example `block-a/face.mp4` and `block-a/screen.mov`.

## Prompt for Claude Code
```text
I have three recording blocks in block-a, block-b and block-c. Each folder has face.mp4 (Osmo Pocket 3) and screen.mov (QuickTime, PodMic audio).

Please:
1. Use the clap at the start of each block to sync face and screen. The PodMic audio on the screen recording is the master audio.
2. Make a Whisper transcript of each block.
3. Wherever I say "retake", cut out that word, the 3-second pause after it, and the bad take just before it (back to the start of that sentence).
4. Trim silences longer than 1.5 seconds down to about 0.5.
5. Overlay my face as a circular bubble in the bottom right. Show it during the talking sections and hide it when I am typing in the terminal.
6. Normalise audio to -14 LUFS.
7. Join the three blocks into one 1080p/30 mp4.
Show me the plan and the commands before running anything. Keep the originals untouched and write results to an output folder.
```

## Checking the cut
- [ ] Watch at 1.5x, with the transcript open
- [ ] Any "retake" left over? Search the transcript
- [ ] Face bubble does not cover the code
- [ ] Audio levels even between blocks
