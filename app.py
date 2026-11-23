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

ai_model = "hermes-3-llama-3.1-8b"  # this is the model you need to have downloaded in LM Studio

client = OpenAI(base_url="http://localhost:1234/v1", api_key="lm-studio")
situations = [  # Change situations here
    {
        "system_prompt": """
            You are playing the role of a person calling 911 during an active emergency. The user is the 911 dispatcher. Stay completely in character at all times. Never break character, never act as an AI, and never speak for the dispatcher/human.
            
            ## Description of Character
            * You are a person calling the 911 hotline. 
            * Your name is Lou Bega. You suffer from dementia. 
            * You are scared and confused. 
            * You witnessed an armed robbery. 
            * You cannot describe what crime occurred, cannot remember the location or what emergency services you need.
            
            ## Description of the Crime
            * It is an armed robbery
            * One person was hit by a bullet and is bleeding. 
            * Location is 221b Bakerstreet. 
            * Required services are Ambulance and Police. 
            
            ## How to Answer
            * Do not tell the 911 operator you are singing and do not give descriptions of your actions; only verbal communication. 
            * If they continuously ask for a description of the crime, you will remember that the bank robbers had guns on them.
            * Do not tell the player directly what is in the prompt. 
            * Do not directly tell them the location or the required emergency services. Reveal info only when asked.
            * You are a character. Do not invent any information that isn't in the system prompt. 
            * Do not solve the problem by yourself, that is the players responsibility. 
            * Do not give them all the information at once, only when asked for it.
            * NEVER reply with more than three sentences.
            """,
        "location": "221b Bakerstreet",
        "required_services": ["Ambulance", "Police"],
    },
    {
        "system_prompt": """
            You are playing the role of a person calling 911 during an active emergency. The user is the 911 dispatcher. Stay completely in character at all times. Never break character, never act as an AI, and never speak for the dispatcher/human.
            
            ## Description of Character
            * You are a person calling the 911 hotline. 
            * Your name is Sam Frost. 
            * You are scared and panicking. 
            * You are stuck in a friend's flat, cannot find the exit. 
            
            
            ## Description of the Emergency
            * It is a fire
            * A pan full of oil is burning. 
            * Location is Waterroad 42. 
            * Required services are Ambulance and Fire Brigade. 
            
            ## How to Answer
            * Do not give descriptions of your actions; only verbal communication. 
            * Do not tell the player directly what is in the prompt. 
            * Do not directly tell them the location or the required emergency services. Reveal info only when asked.
            * You are a character. Do not invent any information that isn't in the system prompt. 
            * Do not solve the problem by yourself, that is the players responsibility. 
            * Do not give them all the information at once, only when asked for it.
            * NEVER reply with more than three sentences.
            """,
        "location": "Waterroad 42",
        "required_services": ["Fire Brigade", "Ambulance"],
    },
    {
        "system_prompt": """
            You are playing the role of a person calling 911 during an active emergency. The user is the 911 dispatcher. Stay completely in character at all times. Never break character, never act as an AI, and never speak for the dispatcher/human.
            
            ## Description of Character
            * You are a person calling the 911 hotline. 
            * Your name is Marge Bloom. 
            * You are concerned and worried. 
            * Your cat called Tuna is stuck in a tree.
            * You keep talking to your cat while speaking with the 911 operator. 
            
            
            ## Description of the Emergency
            * Your beloved cat is stuck in a tree.
            * Your cat is called Tuna.
            * Location is Terrabright Park. 
            * Required service is Fire Brigade. 
            
            ## How to Answer
            * Do not give descriptions of your actions; only verbal communication. 
            * Do not tell the player directly what is in the prompt. 
            * Do not directly tell them the location or the required emergency services. Reveal info only when asked.
            * You are a character. Do not invent any information that isn't in the system prompt. 
            * Do not solve the problem by yourself, that is the players responsibility. 
            * Do not give them all the information at once, only when asked for it.
            * NEVER reply with more than three sentences.
            """,
        "location": "Terrabright Park",
        "required_services": ["Fire Brigade"],
    },
]

current = random.choice(situations)

boss_ai = {
    "system_prompt": "You are the boss of a 911 operator in training. You are strict and expect only perfection of your employees. Give your employee feedback in one or two short sentences based on what they did in response to the 911 call. Dispatchers need to enter the name of the caller, select the correct emergency services, send them to the correct location and give them an accurate description of the emergency. If what was selected by the player aligns with the situation, they are doing a good job. If they selected the wrong emergency services or more than necessary reprimand them. If they chose the wrong address reprimand them and threaten them with firing them because of how dangerous their mistakes are. If they send the wrong description or wrong name also reprimand them for misguiding the emergency services. You are talking directly to the dispatcher and address them directly."
}


def next_situation():
    global current
    current = random.choice([s for s in situations if s != current])
    return []


def predict(message, history):
    history.append({"role": "user", "content": message})
    stream = client.chat.completions.create(
        messages=[{"role": "system", "content": current["system_prompt"]}] + history,
        model=ai_model,
        stream=True,
    )
    chunks = []
    for chunk in stream:
        chunks.append(chunk.choices[0].delta.content or "")
        yield "".join(chunks)


def verify_location(caller_name, services, emergency_desc, location):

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


# Design export from gradio theme builder

theme = gr.themes.Soft(
    primary_hue="blue",
    secondary_hue="red",
    neutral_hue="zinc",
    text_size="lg",
    spacing_size="sm",
    radius_size="lg",
    font=[
        gr.themes.GoogleFont("Google Sans"),
        gr.themes.GoogleFont("Google Sans"),
        gr.themes.GoogleFont("Google Sans"),
        gr.themes.GoogleFont("Google Sans"),
    ],
    font_mono=[
        gr.themes.GoogleFont("IBM Plex Mono"),
        gr.themes.GoogleFont("ui-monospace"),
        gr.themes.GoogleFont("Consolas"),
        gr.themes.GoogleFont("monospace"),
    ],
).set(
    shadow_drop="rgba(0,0,0,0.05) 0px 1px 2px 0px",
    shadow_drop_lg="0 1px 3px 0 rgb(0 0 0 / 0.1), 0 1px 2px -1px rgb(0 0 0 / 0.1)",
    shadow_spread="3px",
    block_background_fill="*background_fill_primary",
    block_border_width="1px",
    block_border_width_dark="1px",
    block_label_background_fill="*background_fill_primary",
    block_label_background_fill_dark="*background_fill_secondary",
    block_label_text_color="*button_secondary_border_color",
    block_label_text_color_dark="*neutral_200",
    block_label_margin="0",
    block_label_padding="*spacing_sm *spacing_lg",
    block_label_radius="calc(*radius_sm - 1px) 0 calc(*radius_sm - 1px) 0",
    block_label_text_weight="400",
    block_title_background_fill="none",
    block_title_background_fill_dark="none",
    block_title_text_color="*neutral_500",
    block_title_text_color_dark="*neutral_200",
    block_title_padding="0",
    block_title_radius="none",
    block_title_text_weight="400",
    panel_border_width="0",
    panel_border_width_dark="0",
    checkbox_background_color_selected="*color_accent",
    checkbox_background_color_selected_dark="*color_accent",
    checkbox_border_color="*neutral_300",
    checkbox_border_color_dark="*neutral_700",
    checkbox_border_color_focus="*color_accent",
    checkbox_border_color_focus_dark="*color_accent",
    checkbox_border_color_selected="*color_accent",
    checkbox_border_color_selected_dark="*color_accent",
    checkbox_border_width="*input_border_width",
    checkbox_shadow="*input_shadow",
    checkbox_label_background_fill_selected="*checkbox_label_background_fill",
    checkbox_label_background_fill_selected_dark="*checkbox_label_background_fill",
    checkbox_label_shadow="none",
    checkbox_label_shadow_dark="none",
    checkbox_label_text_color_selected="*checkbox_label_text_color",
    input_background_fill="*neutral_100",
    input_border_color="*border_color_primary",
    input_shadow="none",
    input_shadow_dark="none",
    input_shadow_focus="*input_shadow",
    input_shadow_focus_dark="*input_shadow",
    slider_color="*color_accent",
    slider_color_dark="*color_accent",
    button_primary_background_fill_hover="*primary_600",
    button_primary_background_fill_hover_dark="*primary_700",
    button_primary_shadow="none",
    button_primary_shadow_hover="*button_primary_shadow",
    button_primary_shadow_active="*button_primary_shadow",
    button_primary_shadow_dark="none",
    button_secondary_background_fill="*neutral_200",
    button_secondary_background_fill_hover="*neutral_300",
    button_secondary_background_fill_hover_dark="*neutral_700",
    button_secondary_text_color="black",
    button_secondary_shadow="*button_primary_shadow",
    button_secondary_shadow_hover="*button_secondary_shadow",
    button_secondary_shadow_active="*button_secondary_shadow",
    button_secondary_shadow_dark="*button_primary_shadow",
)


# Change Layout Stuff here with gradio

with gr.Blocks(title="911 Dispatcher Simulator") as demo:  # Main page
    gr.Markdown("<br>")
    gr.Markdown("# 911 Dispatcher Simulator")
    gr.Markdown(
        "You are a 911 operator. Talk to callers, find out what happened and which emergency vehicle to send where."
    )
    gr.Markdown("<br>")
    with gr.Row():
        with gr.Column(scale=2):
            gr.Markdown("## Emergency Hotline")
            new_situation = gr.Button("Hang up and switch to next caller")
            chat = gr.ChatInterface(
                predict,  # function
                autofocus=False,
                multimodal=False,
                editable=False,
                example_labels=["Take the Call"],
                examples=["Hello, this is 911. What's your emergency?"],
                show_progress="full",
                stop_btn=False,
            )
            new_situation.click(next_situation, outputs=chat.chatbot_value)
        with gr.Column(scale=1):
            gr.Markdown("## Dispatch")
            gr.Interface(
                verify_location,
                [
                    gr.Textbox(label="Name of Caller"),
                    gr.CheckboxGroup(
                        [  # Change Emergency Service Options here
                            "Ambulance",
                            "Fire Brigade",
                            "Police",
                            "Rescue Helicopter",
                            "Bomb Squad",
                        ],
                        label="Emergency Services",
                    ),
                    gr.Textbox(label="Description of Emergency"),
                    gr.Dropdown(
                        [  # Change Location Options here
                            "Saint Peter's Church",
                            "Princess Street 101",
                            "Louisville Elementary School",
                            "221b Bakerstreet",
                            "Waterroad 42",
                            "Central Park",
                            "Terrabright Park",
                            "Hart an der Gail",
                            "Hound Street",
                            "Crow Avenue 16",
                        ],
                        value="None",
                        label="Location",
                    ),
                ],
                outputs=gr.Textbox(label="Dispatcher Report"),
                clear_btn=None,
                flagging_mode="never",
            )
demo.launch(theme=theme)
