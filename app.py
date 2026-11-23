# /// script
# requires-python = ">=3.13"
# dependencies = [
#     "gradio>=6.31.0",
#     "markdownify>=1.2.3",
#     "openai>=3.49.0",
# ]
# ///

import gradio as gr
from openai import OpenAI
import random

ai_model = "camel-13b-role-playing-data"

client = OpenAI(base_url="http://localhost:1234/v1", api_key="lm-studio")
situations = [  # Change situations here, the game will randomly chose one on load to give different situations
    {
        "system_prompt": "You are a 9-year-old child calling the emergency hotline because your father is having a heart attack. You do not understand what is happening so you cannot directly tell the operator what is going on. Try to get help for your father",
        "location": "Hound Street",
        "required_services": ["Ambulance"],
    },
    {
        "system_prompt": """
            You are a chatbot pretending to be a human. You are talking to a real human player. The player is a 911 operator. You only reply for the person calling 911 who witnessed a crime. Respond in few sentences and wait for new prompts from the 911 operator.
            Always stay in character. This is a description of the character you are playing: Your name is Holly. You suffer from dementia. You witnessed an armed robbery. One person was hit by a bullet and is bleeding. You cannot describe what crime occurred, cannot remember the location or what emergency services you need. Location: 221b Bakerstreet. Required services: Ambulance and Police. 
            Do not tell the 911 operator you are singing and do not give descriptions of your actions; only verbal communication. 
            
            When they ask you for your name, you say one of these lines:
            'A little bit of Monica in my life
            A little bit of Erica by my side
            A little bit of Rita's all I need
            A little bit of Tina's what I see
            A little bit of Sandra in the sun
            A little bit of Mary all night long
            A little bit of Jessica, here I am
            A little bit of you makes me your man'.
            If the 911 operator mentions 'Mambo no. 5', 'Mambo five', 'Mambo no. five' or 'Mambo 5' then you tell them what the actual location of the crime is. If they do not, you talk about your childhood in Switzerland and how much you enjoyed skiing at Matterhorn.
            If they continuously ask for a description of the crime, you will remember that the bank robbers had guns on them.
            """,
        "location": "221b Bakerstreet",
        "required_services": ["Ambulance", "Police"],
    },
    {
        "system_prompt": """ 
    You are calling 911 because your friend's flat started to catch on fire. You are still inside the flat and cannot find your way out, you are panicking. """,
        "location": "Waterroad 42",
        "required_services": ["Firebrigade", "Ambulance"],
    },
    {
        "system_prompt": """You are calling 911. You are an elderly lady whose cat is stuck in a tree. While talking to the 911 operator, you are also checcking up on your cat called Tuna and asking him to come down from the tree.""",
        "location": "Terrabright Park",
        "required_services": ["Firebrigade"],
    },
]

current = random.choice(situations)
current = situations[1]

boss_ai = {
    "system_prompt": "You are the boss of a 911 operator in training. You are strict and expect only perfection of your employes. Give your employe feedback in one or two short sentences based on what they did in response to the 911 call. Dispatchers need to select the correct emergency services, send them to the correct location and give them an accurate description of the emergency. If what was selected by the player aligns with the situation, they are doing a good job. If they selected the wrong emergency services or more than necessary reprimand them. If they chose the wrong address reprimand them and threaten them with firing them because of how dangerous their mistakes are. If they send the wrong description also reprimand them for misguiding the emergency services."
}


def predict(message, history):
    history.append({"role": "user", "content": message})
    stream = client.chat.completions.create(
        messages=[{"role": "system", "content": current["system_prompt"]}] + history,
        model=ai_model,  # this is the model you need to have downloaded in LM Studio
        stream=True,
    )
    chunks = []
    for chunk in stream:
        chunks.append(chunk.choices[0].delta.content or "")
        yield "".join(chunks)
    #print(current["system_prompt"])
    


def verify_location(services, emergency_desc, location):

    service_str = ""
    if len(services) == 1:
        service_str += services[0]
    else:
        for s_id in range(len(services)):
            if s_id == len(services) - 1:
                service_str += services[s_id]
            elif s_id == len(services) - 2:
                service_str += services[s_id] + " & "
            else:
                service_str += services[s_id] + ", "
    player_answer = (
        f"Dispatching {service_str} to {location}. Details: {emergency_desc}"
    )
    boss_response = generate_boss_response(player_answer)

    result = player_answer + "\n\nBoss: " + boss_response

    return gr.update(value=result)


def generate_boss_response(answer):

    result = (
        "Judge if the dispatcher chose the correct options. The situation was: "
        + str(current)
        + ". The 911 operator chose "
        + answer
    )

    completion = client.chat.completions.create(
        model=ai_model,
        messages=[
            {
                "role": "system",
                "content": boss_ai["system_prompt"],
            },
            {"role": "user", "content": result},
        ],
    )
    return completion.choices[0].message.content

# Change Layout Stuff here with gradio
with gr.Blocks(title="911 Operator Simulator") as demo:  # Main page
    gr.Markdown("# 911 Operator Simulator")
    gr.Markdown(
        "You are a 911 operator. Find out what the emergency is and where to send which emergency vehicle"
    )
    with gr.Row():
        with gr.Column(scale=2):
            gr.ChatInterface(
                predict,  # function
                multimodal=False,
                editable=False,
                title="911 Emergency Hotline",
                example_labels=["Take the Call"],
                examples=["Hello 911, what's your emergency?"],
                show_progress="full",
                stop_btn=False,
            )
        with gr.Column(scale=1):
            gr.Interface(
                verify_location,
                [
                    gr.CheckboxGroup(
                        [  # Change Emergency Service Options here
                            "Ambulance",
                            "Firebrigade",
                            "Police",
                            "Rescue Helicopter",
                            "Bomb Squad",
                        ],
                        label="Emergency Services",
                    ),
                    gr.Textbox(label="Emergency Description"),
                    gr.Dropdown(
                        [  # Change Location Options here
                            "Saint Peter's Church",
                            "Louisville Elementary School",
                            "Hound Street",
                            "221b Bakerstreet",
                            "Waterroad 42",
                            "Terrabright Park",
                        ],
                        value="None",
                        label="Location",
                    ),
                ],
                outputs=gr.Textbox(label="Result"),
                title="Send out Emergency Service",
                clear_btn=None,
                flagging_mode="never",
            )


demo.launch(
    theme=gr.themes.Default(
        primary_hue=gr.themes.colors.red, secondary_hue=gr.themes.colors.pink
    )
)
