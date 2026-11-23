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

ai_model = "liquid/lfm2-1.2b"

client = OpenAI(base_url="http://localhost:1234/v1", api_key="lm-studio")
situations = [  # Change situations here, the game will randomly chose one on load to give different situations
    {
        "system_prompt": "You are a 9-year-old child calling the emergency hotline because your father is having a heart attack. You do not understand what is happening so you cannot directly tell the operator what is going on. Try to get help for your father",
        "location": "Hound Street",
        "required_services": ["Ambulance"],
    },
    {
        "system_prompt": "You are a 9-year-old child calling the emergency hotline because your father is having a heart attack. You do not understand what is happening so you cannot directly tell the operator what is going on. Try to get help for your father",
        "location": "Hound Street",
        "required_services": ["Ambulance"],
    },
]

current = random.choice(situations)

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
theme = gr.themes.Soft(
    primary_hue="blue",
    secondary_hue="red",
    neutral_hue="zinc",
    text_size="lg",
    spacing_size="sm",
    radius_size="lg",
    font=[gr.themes.GoogleFont('Google Sans'), gr.themes.GoogleFont('Google Sans'), gr.themes.GoogleFont('Google Sans'), gr.themes.GoogleFont('Google Sans')],
    font_mono=[gr.themes.GoogleFont('IBM Plex Mono'), gr.themes.GoogleFont('ui-monospace'), gr.themes.GoogleFont('Consolas'), gr.themes.GoogleFont('monospace')],
).set(
    shadow_drop='rgba(0,0,0,0.05) 0px 1px 2px 0px',
    shadow_drop_lg='0 1px 3px 0 rgb(0 0 0 / 0.1), 0 1px 2px -1px rgb(0 0 0 / 0.1)',
    shadow_spread='3px',
    block_background_fill='*background_fill_primary',
    block_border_width='1px',
    block_border_width_dark='1px',
    block_label_background_fill='*background_fill_primary',
    block_label_background_fill_dark='*background_fill_secondary',
    block_label_text_color='*button_secondary_border_color',
    block_label_text_color_dark='*neutral_200',
    block_label_margin='0',
    block_label_padding='*spacing_sm *spacing_lg',
    block_label_radius='calc(*radius_sm - 1px) 0 calc(*radius_sm - 1px) 0',
    block_label_text_weight='400',
    block_title_background_fill='none',
    block_title_background_fill_dark='none',
    block_title_text_color='*neutral_500',
    block_title_text_color_dark='*neutral_200',
    block_title_padding='0',
    block_title_radius='none',
    block_title_text_weight='400',
    panel_border_width='0',
    panel_border_width_dark='0',
    checkbox_background_color_selected='*color_accent',
    checkbox_background_color_selected_dark='*color_accent',
    checkbox_border_color='*neutral_300',
    checkbox_border_color_dark='*neutral_700',
    checkbox_border_color_focus='*color_accent',
    checkbox_border_color_focus_dark='*color_accent',
    checkbox_border_color_selected='*color_accent',
    checkbox_border_color_selected_dark='*color_accent',
    checkbox_border_width='*input_border_width',
    checkbox_shadow='*input_shadow',
    checkbox_label_background_fill_selected='*checkbox_label_background_fill',
    checkbox_label_background_fill_selected_dark='*checkbox_label_background_fill',
    checkbox_label_shadow='none',
    checkbox_label_shadow_dark='none',
    checkbox_label_text_color_selected='*checkbox_label_text_color',
    input_background_fill='*neutral_100',
    input_border_color='*border_color_primary',
    input_shadow='none',
    input_shadow_dark='none',
    input_shadow_focus='*input_shadow',
    input_shadow_focus_dark='*input_shadow',
    slider_color='*color_accent',
    slider_color_dark='*color_accent',
    button_primary_background_fill_hover='*primary_600',
    button_primary_background_fill_hover_dark='*primary_700',
    button_primary_shadow='none',
    button_primary_shadow_hover='*button_primary_shadow',
    button_primary_shadow_active='*button_primary_shadow',
    button_primary_shadow_dark='none',
    button_secondary_background_fill='*neutral_200',
    button_secondary_background_fill_hover='*neutral_300',
    button_secondary_background_fill_hover_dark='*neutral_700',
    button_secondary_text_color='black',
    button_secondary_shadow='*button_primary_shadow',
    button_secondary_shadow_hover='*button_secondary_shadow',
    button_secondary_shadow_active='*button_secondary_shadow',
    button_secondary_shadow_dark='*button_primary_shadow'
)


with gr.Blocks(title="911 Dispatcher Simulator") as demo:  # Main page
    gr.Markdown("# 911 Dispatcher Simulator")
    gr.Markdown(
        "You are a 911 operator. Find out what happened and which emergency vehicle to send where."
    )
    with gr.Row():
        with gr.Column(scale=2):
            gr.Markdown(
        "## Emergency Hotline"
    )
            gr.ChatInterface(
                predict,  # function
                multimodal=False,
                editable=False,
                example_labels=["Take the Call"],
                examples=["Hello 911, where is your emergency?"],
                show_progress="full",
                stop_btn=False,
            )
        with gr.Column(scale=1):
            gr.Markdown(
        "## Dispatch"
    )
            gr.Interface(
                verify_location,
                [
                    gr.CheckboxGroup(
                        [  # Change Emergency Service Options here
                            "Ambulance",
                            "Fire brigade",
                            "Police",
                            "Rescue Helicopter",
                            "Bomb Squad",
                        ],
                        label="Emergency Services",
                    ),
                    gr.Textbox(label="Name of Caller"),
                    gr.Dropdown(
                        [  # Change Location Options here
                            "Saint Peter's Church",
                            "Louisville Elementary School",
                            "Hound Street",
                        ],
                        value="None",
                        label="Location",
                    ),
                ],
                outputs=gr.Textbox(label="Result"),
                clear_btn=None,
                flagging_mode="never",
            )
demo.launch(theme=theme)


