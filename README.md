# LLM Chatbot Assignment: 911 Dispatch Simulator

This is an assignment for Advanced Topics in Computer Graphics.
In it you play as a 911 Dispatch operator and interact with a local AI model that pretends to be a 911 caller. 
Try to get all necessary information for a dispatch and try not to get fired by the boss AI.

---

## How To...

Instructions for fellow team members

### Preparation

#### Download the repository

1. Open GitHub Desktop
2. Click on `File` -> `Clone Repository`
3. Select the repository and choose a local path
4. GitHub Desktop will download all files to that folder so remember it

#### Install uv to easily run python projects

1. Open PowerShell on Windows
2. run the command `powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"`

#### Prepare LM Studio

1. Download LM Studio
2. Download the model required in `app.py` (currently `hermes-3-llama-3.1-8b`)
3. Under `Model Server` (second icon on the left) make sure `Status` is `running`
4. Make sure LM Studio is running in the background when you want to try the webapp

#### Create a branch on github (only first time)

1. Open GitHub Desktop
2. Click on Current branch -> New branch
3. Give your branch a name like `Maggie-Programming`
4. Make sure when you push changes you push them on your branch only

### Make Changes

#### Use Github Desktop

1. Always `Fetch` for new changes before starting to work on it (to be safe)
2. `Pull` changes onto your computer if there are any
3. Make Changes
4. `Commit` Changes with a short description of what you did
5. When you are done for today or with a feature you `Push` your changes so everyone can see them
6. Repeat if you make new changes

#### Edit files

1. Open Visual Studio Code
2. Go to the Explorer in VS Code, right click and add the folder you downloaded through GitHub Desktop.
3. Edit the files in VS Code (`app.py`)

#### Run the webapp

1. Open a Terminal by clicking `Terminal` -> `New Terminal`
2. Enter the command and hit `uv run app.py`
3. Wait until it says `Running on local URL: http://...`
4. Enter the link (e.g. `http://127.0.0.1:7860`) into your browser to see the webapp

#### Restart the program

1. Click on the terminal in VS Code
2. Hit `CTRL` + `C` to end the program
3. Wait until the program has ended and it shows the prompt (e.g. `C:\Users\magda\...\llm-chatbot>`)
4. To restart type `uv run app.py` again

## Important Resources

- [uv Documentation](https://docs.astral.sh/uv/getting-started/installation/)
- [Gradio Interface Documentation](https://gradio.app/docs/gradio/interface)
